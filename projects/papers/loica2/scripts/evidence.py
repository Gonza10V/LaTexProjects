"""Reproduce manuscript data and figures from a supplied LOICA working tree."""
import argparse
import hashlib
import importlib.metadata as metadata
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import zipfile

os.environ.setdefault('MPLCONFIGDIR', '/private/tmp/loica2-paper-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

parser = argparse.ArgumentParser()
parser.add_argument('--loica-root', type=Path, required=True)
parser.add_argument('--snapshot-manifest', type=Path, help='Recorded manifest for an unpacked source archive')
args = parser.parse_args()
root = args.loica_root.resolve()
sys.path.insert(0, str(root / 'src'))
sys.path.insert(0, str(root / 'examples'))
import loica as lc
from loica.project import to_project, from_project
from loica.standards import sid
from gallery_models import distributed_samples
import roadrunner

paper = Path(__file__).resolve().parents[1]
data = paper / 'data/processed'
figs = paper / 'figures/generated'
sources = paper / 'sources'
for p in (data, figs, sources):
    p.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.spines.top': False,
                     'axes.spines.right': False, 'pdf.fonttype': 42, 'svg.fonttype': 'none'})
colors = ['#55347c', '#16867c', '#cf7144']

paths = sorted({p for folder in ('src', 'tests', 'examples', 'docs') for p in (root / folder).rglob('*')
                if p.is_file() and p.suffix in ('.py', '.md', '.json', '.html', '.js')
                and '__pycache__' not in p.parts}
               | {root / p for p in ('pyproject.toml', 'uv.lock', 'README.md', 'CHANGELOG.md', 'LICENSE')})
hashes = {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
recorded = json.loads(args.snapshot_manifest.read_text()) if args.snapshot_manifest else None
if recorded is not None:
    assert hashes == recorded['file_sha256'], 'Unpacked source does not match recorded snapshot'
with zipfile.ZipFile(sources / 'loica-source-snapshot.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for p in paths:
        z.write(p, p.relative_to(root))
manifest = {'base_commit': (recorded['base_commit'] if recorded else subprocess.check_output(['git', '-C', str(root), 'rev-parse', 'HEAD'], text=True).strip()),
            'working_tree_status': (recorded['working_tree_status'] if recorded else subprocess.check_output(['git', '-C', str(root), 'status', '--short'], text=True)),
            'file_sha256': hashes,
            'snapshot_sha256': hashlib.sha256((sources/'loica-source-snapshot.zip').read_bytes()).hexdigest(),
            'manifest_digest': hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest(),
            'python': platform.python_version(), 'platform': platform.platform(),
            'packages': {x: metadata.version(x) for x in ('loica','numpy','scipy','pandas','matplotlib','libroadrunner','python-libsbml','pytest')},
            'git_remote': 'https://github.com/DRAGGON-Lab/LOICA', 'source_kind': 'local working tree, not a clean release'}
(sources/'source-manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')

def run(samples, name, times, method='BDF', rtol=1e-9, atol=1e-11):
    assay = lc.Assay(name, samples=samples, simulation=lc.Simulation(times.tolist(), method=method, rtol=rtol, atol=atol))
    frame = assay.run()
    frame.to_csv(data/f'{name}.csv', index=False)
    assay.last_run.save(data/f'{name}.run.json')
    return frame

def trace(frame, signal, sample=None):
    selected = frame[frame.signal_id == signal]
    if sample is not None:
        selected = selected[selected.sample_id == sample]
    return selected.value.to_numpy()

def save(fig, name):
    fig.savefig(figs/f'{name}.pdf', bbox_inches='tight')
    fig.savefig(figs/f'{name}.png', dpi=180, bbox_inches='tight')
    plt.close(fig)

p = lc.Pro('P', degradation_rate=0.1)
d = lc.DNA('D')
d.add_function(lc.Function('expression', lc.Constitutive(5), outputs={'product':p}))
s = lc.Strain('cell', genetic_network=lc.GeneticNetwork('reporter', [d,p]))
a = lc.Sample.from_strain('low', s, intracellular={p:10})
b = lc.Sample.from_strain('high', s, intracellular={p:80})
times = np.linspace(0,100,201)
reference = 50 + (10-50)*np.exp(-0.1*times)
rows=[]
curves={}
for method in ('RK45','BDF'):
    for tol in (1e-5,1e-7,1e-9):
        frame = run([a], f'production_{method}_{tol:.0e}', times, method, tol, tol/100)
        y=trace(frame,'strain/cell/molecule/P')
        error=float(np.max(abs(y-reference)))
        rows.append({'method':method,'rtol':tol,'atol':tol/100,'max_abs_error_count_per_cell':error,'error_over_50':error/50})
        curves[method,tol]=y
pd.DataFrame(rows).to_csv(data/'convergence.csv',index=False)
assert all(r['max_abs_error_count_per_cell']<1e-5 for r in rows if r['rtol']==1e-9)
for method in ('RK45','BDF'):
    errors=[r['max_abs_error_count_per_cell'] for r in rows if r['method']==method]
    assert errors[-1]<errors[0]

initial = (a.initial_state(), b.initial_state(), p.count)
pair = run([a,b], 'reuse', times)
again = run([a,b], 'reuse_repeat', times)
assert pair.drop(columns=['run_id', 'assay_id']).equals(again.drop(columns=['run_id', 'assay_id']))
assert initial == (a.initial_state(), b.initial_state(), p.count)
assert from_project(json.loads(json.dumps(to_project(a)))).compile().digest == a.compile().digest
(data/'production.project.json').write_text(json.dumps(to_project(a),indent=2)+'\n')
a.export_sbml(data/'production.sbml.xml')
rr=roadrunner.RoadRunner(str(data/'production.sbml.xml'))
rr.integrator.relative_tolerance=1e-10
rr.integrator.absolute_tolerance=1e-12
exported=rr.simulate(0,100,201,selections=['time',sid('strain/cell/molecule/P')])[:,1]
pd.DataFrame({'time_s':times,'analytic':reference,'RK45':curves['RK45',1e-9], 'BDF':curves['BDF',1e-9], 'RoadRunner':exported}).to_csv(data/'production_comparison.csv',index=False)
assert np.max(abs(exported-reference))<1e-5

inside=lc.Chemical('inside',count=100)
outside=lc.Chemical('outside',compartment='extracellular')
cell=lc.Strain('transport',genetic_network=lc.GeneticNetwork('pool',[inside]),
               chassis=lc.Chassis(cell_volume=1e-15),permeability={inside:lc.Permeability('exchange',0.1,'passive')})
env=lc.Environment('medium',genomic_network=lc.GenomicNetwork('population',[cell]),components=[outside],
                   volume=1e-11,interfaces={cell.port('exchange'):outside})
transport=lc.Sample('closed',environment=env,conditions=lc.Conditions(populations={cell:1000}))
q=1e-15/1e-11
xeq=q*100000/(1+1000*q)
xref=xeq+(100-xeq)*np.exp(-0.1*(1+1000*q)*times)
transport_rows=[]
transport_curves={}
for method in ('RK45','BDF'):
    frame=run([transport],f'transport_{method}',times,method)
    x=trace(frame,'strain/transport/molecule/inside')
    # Use emitted IDs for extracellular pools rather than guessed names.
    ext_id=next(o['id'] for o in transport.compile().observations if o['signal']=='outside')
    e=trace(frame,ext_id)
    total=1000*x+e
    residual=float(np.max(abs(total-100000))/100000)
    assert residual<1e-7
    transport_rows.append({'method':method,'max_abs_error_count_per_cell':float(np.max(abs(x-xref))),
                           'relative_total_residual':residual})
    transport_curves[method]=(x,e,total)
pd.DataFrame(transport_rows).to_csv(data/'transport_summary.csv',index=False)

fig,ax=plt.subplots(1,3,figsize=(10,3.05),layout='constrained')
ax[0].plot(times,reference,color='black',lw=2,label='Analytical')
ax[0].plot(times[::10],curves['BDF',1e-9][::10],'o',ms=3,mfc='white',color=colors[0],label='BDF')
ax[0].plot(times,trace(pair,'strain/cell/molecule/P','high'),color=colors[1],label='Initial count 80')
ax[0].set(title='A  Reusable production model',xlabel='Time (s)',ylabel='Protein (molecules/cell)')
ax[0].legend(fontsize=7)
for method,col in zip(('RK45','BDF'),colors):
    subset=[r for r in rows if r['method']==method]
    ax[1].loglog([r['rtol'] for r in subset],[r['max_abs_error_count_per_cell'] for r in subset],'o-',label=method,color=col)
ax[1].invert_xaxis()
ax[1].set(title='B  Reference error',xlabel='Relative solver tolerance',ylabel='Max. error (molecules/cell)')
ax[1].legend(fontsize=7)
x,e,total=transport_curves['BDF']
ax[2].plot(times,1000*x,color=colors[0],label='Intracellular total')
ax[2].plot(times,e,color=colors[1],label='Extracellular total')
ax[2].plot(times,total,'--',color='black',label='Combined')
ax[2].set(title='C  Conservative exchange',xlabel='Time (s)',ylabel='Molecules (whole system)')
ax[2].ticklabel_format(axis='y',style='sci',scilimits=(0,0))
ax[2].legend(fontsize=7)
save(fig,'verification')

samples=distributed_samples()
tg=np.linspace(0,2000,401)
distributed={method:run(samples,'distributed_'+method,tg,method,1e-8,1e-10) for method in ('RK45','BDF')}
fig,axes=plt.subplots(2,2,figsize=(9,5.3),layout='constrained',sharex=True,sharey='row')
gallery_summary=[]
for j,sample in enumerate(samples):
    (data/f'{sample.id}.project.json').write_text(json.dumps(to_project(sample),indent=2)+'\n')
    reference_frame=distributed['RK45'].query('sample_id == @sample.id')
    candidate_frame=distributed['BDF'].query('sample_id == @sample.id')
    max_norm=0.
    for signal_id in reference_frame.signal_id.unique():
        yr=trace(reference_frame,signal_id)
        yc=trace(candidate_frame,signal_id)
        max_norm=max(max_norm,float(np.max(abs(yc-yr))/max(1,float(np.max(abs(yr))))))
    gallery_summary.append({'sample':sample.id,'max_signal_normalized_solver_difference':max_norm})
    for i,col in enumerate(colors,1):
        y=trace(candidate_frame,f'strain/strain_{i}/molecule/synthase')
        axes[0,j].plot(tg,y,color=col,label=f'Strain {i}')
        external_id=next(o['id'] for o in sample.compile().observations if o['signal']==f'signal_{i}')
        axes[1,j].plot(tg,trace(candidate_frame,external_id),color=col,label=f'Signal {i}')
    axes[0,j].set_title(('A  Connected community','B  Secretion link interrupted')[j])
    axes[0,j].set_ylabel('Synthase (molecules/cell)')
    axes[1,j].set_ylabel('Medium signal (molecules)')
    axes[1,j].set_xlabel('Time (s)')
    axes[1,j].ticklabel_format(axis='y',style='sci',scilimits=(0,0))
    axes[0,j].legend(fontsize=7)
save(fig,'distributed')
pd.DataFrame(gallery_summary).to_csv(data/'distributed_summary.csv',index=False)
summary={'production':rows,'transport':transport_rows,'reuse_passed':True,'native_digest_roundtrip':True,
         'roadrunner_max_absolute_reference_error':float(np.max(abs(exported-reference))),
         'roadrunner_max_absolute_BDF_difference':float(np.max(abs(exported-curves['BDF',1e-9]))),
         'distributed':gallery_summary,'source_manifest_digest':manifest['manifest_digest']}
(data/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')

def texnum(x):
    mant, exp=f'{x:.2e}'.split('e')
    return rf'{mant}\times 10^{{{int(exp)}}}'
tex=['% Generated by scripts/evidence.py; do not hand-edit.']
for method in ('RK45','BDF'):
    code='RK' if method=='RK45' else 'BDF'
    best=next(r for r in rows if r['method']==method and r['rtol']==1e-9)
    tex.append(rf'\newcommand{{\{code}Error}}{{\ensuremath{{{texnum(best["max_abs_error_count_per_cell"])}}}}}')
tex += [rf'\newcommand{{\RRError}}{{\ensuremath{{{texnum(summary["roadrunner_max_absolute_reference_error"])}}}}}',
        rf'\newcommand{{\RRBDFError}}{{\ensuremath{{{texnum(summary["roadrunner_max_absolute_BDF_difference"])}}}}}',
        rf'\newcommand{{\ConservationError}}{{\ensuremath{{{texnum(max(r["relative_total_residual"] for r in transport_rows))}}}}}',
        rf'\newcommand{{\ConnectedError}}{{\ensuremath{{{texnum(gallery_summary[0]["max_signal_normalized_solver_difference"])}}}}}',
        rf'\newcommand{{\BrokenError}}{{\ensuremath{{{texnum(gallery_summary[1]["max_signal_normalized_solver_difference"])}}}}}']
(paper/'src/numbers.tex').write_text('\n'.join(tex)+'\n')
table=[]
for i in range(3):
    r,b=rows[i],rows[i+3]
    table.append(rf'$10^{{{int(np.log10(r["rtol"]))}}}$ & ${texnum(r["max_abs_error_count_per_cell"])}$ & ${texnum(b["max_abs_error_count_per_cell"])}$ \\')
(paper/'src/convergence-rows.tex').write_text('\\newcommand{\\ConvergenceRows}{%\n'+'\n'.join(table)+'%\n}\n')
assert hashes=={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}, 'Source changed during evidence generation'
print(json.dumps(summary,indent=2))
