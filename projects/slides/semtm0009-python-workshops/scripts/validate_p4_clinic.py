"""Restart/run-all, portability, release and independent Selkov checks; no installers."""
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import types
from unittest.mock import patch

import nbformat
from nbclient import NotebookClient
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq
from scipy.signal import find_peaks
from generate_p4_clinic import ROOT, SLUG, MODEL, SIMULATE, EQUILIBRIUM, JACOBIAN, BOOTSTRAP, PACKAGE_REF

sys.path.insert(0,str(ROOT/'python'))
from semtm0009 import numerical_jacobian


def bootstrap_checks():
    """Exercise all installer branches without an installation or network call."""
    import builtins
    original = builtins.__import__
    calls=[]
    def no_colab(name,*args,**kwargs):
        if name=='google.colab':
            raise ImportError('local runtime')
        return original(name,*args,**kwargs)
    with patch('builtins.__import__',side_effect=no_colab), patch('subprocess.check_call',side_effect=lambda args:calls.append(args)):
        scope={}; exec(BOOTSTRAP,scope)
    assert not scope['IN_COLAB'] and calls==[]
    google=types.ModuleType('google'); google.__path__=[]
    colab=types.ModuleType('google.colab'); google.colab=colab
    with patch.dict(sys.modules,{'google':google,'google.colab':colab}), patch('subprocess.check_call',side_effect=lambda args:calls.append(args)):
        scope={}; exec(BOOTSTRAP,scope)
    assert scope['IN_COLAB'] and len(calls)==1
    assert calls[0][-1].endswith('@'+PACKAGE_REF)
    return {'local_installer_calls':0,'mock_colab_installer_calls':1,'installed':False}


def execute(audience,cwd,package_path=None,export=None):
    path=ROOT/'notebooks'/audience/(SLUG+'.ipynb')
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    notebook=nbformat.read(path,as_version=4)
    nbformat.validate(notebook)
    assert all(not c.get('outputs') and c.get('execution_count') is None for c in notebook.cells if c.cell_type=='code')
    for cell in notebook.cells:
        if cell.id=='p4-imports' and export:
            cell.source=cell.source.replace('FIGURE_DIRECTORY = Path.cwd() / "figures/generated"',f'FIGURE_DIRECTORY = Path({str(export)!r})')
    env=dict(os.environ)
    if package_path:
        env['PYTHONPATH']=str(package_path)
    NotebookClient(notebook,timeout=300,kernel_name='python3',resources={'metadata':{'path':str(cwd)}},
        on_cell_start=lambda cell,cell_index: print(f'{audience}: {cell.id}',flush=True)).execute(env=env)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    suffix='isolated' if package_path else audience
    nbformat.write(notebook,ROOT/'notebooks/executed'/(SLUG+'.'+suffix+'.executed.ipynb'))
    images=[]
    for cell in notebook.cells:
        for output in cell.get('outputs',[]):
            data=output.get('data',{}).get('image/png')
            if data:
                images.append(base64.b64decode(data))
    if export:
        files=list(export.glob('p4-*.png'))
        exported={f.read_bytes() for f in files}
        assert all(data in exported for data in images)
        assert len(images)==len(files), (len(images),len(files))
    return {'sha256':digest,'cells':len(notebook.cells),'inline_images':len(images),'restart_run_all':True},images


def main():
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--reviewed-package",type=Path,help="Directory containing semtm0009 from the pinned commit (no installation)")
    args=parser.parse_args()
    import platform, matplotlib
    report={'bootstrap':bootstrap_checks(),'remote_colab':'not_run',
        'runtime':{'Python':platform.python_version(),'NumPy':np.__version__,
            'SciPy':scipy.__version__,'Matplotlib':matplotlib.__version__},
        'reviewed_package_ref':PACKAGE_REF}
    tex=(ROOT/'src'/(SLUG+'.tex')).read_text()
    tex=tex.replace(r'\input{p4-expanded}',(ROOT/'src/p4-expanded.tex').read_text())
    student=nbformat.read(ROOT/'notebooks/student'/(SLUG+'.ipynb'),as_version=4)
    instructor=nbformat.read(ROOT/'notebooks/instructor'/(SLUG+'.ipynb'),as_version=4)
    headings=[c.source.splitlines()[0].removeprefix('## ') for c in student.cells if c.id.endswith('-heading')]
    assert headings==re.findall(r'\\section\{([^}]+)\}',tex)
    assert all('instructor-only' not in c.metadata.get('tags',[]) for c in student.cells)
    assert all('p4-private' not in c.source and 'p4-private' not in c.id for c in student.cells)
    shared={c.id:c.source for c in student.cells if c.id not in ['p4-title','p4-imports']}
    assert all(c.source==shared[c.id] for c in instructor.cells if c.id in shared)
    assert 'p4-basal-comparison' in tex
    for cell in student.cells:
        listing=ROOT/'src/listings'/(cell.id+'.py')
        if listing.exists():
            assert listing.read_text()==cell.source+'\n'
    manifest=(ROOT/'release/student-files.txt').read_text().splitlines()
    assert f'notebooks/student/{SLUG}.ipynb' in manifest
    assert not any(re.search(r'instructor|solutions|executed|validation|private',x) for x in manifest)
    report['student'],student_images=execute('student',ROOT)
    # A fresh directory prevents stale exports from satisfying image parity.
    with tempfile.TemporaryDirectory(prefix='p4-export-') as folder:
        export=Path(folder)
        report['instructor'],_=execute('instructor',ROOT,export=export)
        for f in export.iterdir():
            if not f.name.startswith('p4-private'):
                shutil.copy2(f,ROOT/'figures/generated'/f.name)
            else:
                private=ROOT/'validation/private-figures'; private.mkdir(exist_ok=True)
                shutil.copy2(f,private/f.name)
    # Supply only the package, not the repository, to an isolated working directory.
    with tempfile.TemporaryDirectory(prefix='p4-portability-') as folder:
        sandbox=Path(folder); package=sandbox/'supplied-package'; package.mkdir()
        supplied = args.reviewed_package or ROOT/'python'
        assert (supplied/'semtm0009/__init__.py').is_file()
        shutil.copytree(supplied/'semtm0009',package/'semtm0009',ignore=shutil.ignore_patterns('__pycache__'))
        work=sandbox/'work'; work.mkdir()
        report['isolated'],isolated_images=execute('student',work,package_path=package)
        assert not (work/'python').exists() and not (work/'figures').exists()
        assert isolated_images==student_images
        report['isolated']['package_source']='explicit pinned-commit source' if args.reviewed_package else 'explicit repository package copy'
        report['isolated']['package_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((supplied/'semtm0009').glob('*.py'))}
    report['package_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'python/semtm0009').glob('*.py'))}
    # Independent numerical checks, in addition to executable notebook assertions.
    scope={'np':np,'solve_ivp':solve_ivp,'root':root,'numerical_jacobian':numerical_jacobian,'p':{'a':.1,'b':.6}}
    for source in [MODEL,SIMULATE,EQUILIBRIUM,JACOBIAN]:
        exec(source,scope)
    rhs,eq,jac,integrate=[scope[k] for k in ['selkov','equilibrium','jacobian','integrate']]
    metrics={}
    for b in [.3,.6,.9]:
        p={'a':.1,'b':b}; z=eq(b)
        residual=float(np.linalg.norm(rhs(0,z,p),np.inf)); assert residual<1e-12
        h=1e-5
        numeric=np.column_stack([(rhs(0,z+h*v,p)-rhs(0,z-h*v,p))/(2*h) for v in np.eye(2)])
        error=float(np.max(np.abs(jac(z,p)-numeric))); assert error<1e-8
        x=np.linspace(0,3,1001); q=.1+x*x
        assert np.max(np.abs(rhs(0,[x,x/q],p)[0]))<1e-12
        assert np.max(np.abs(rhs(0,[x,b/q],p)[1]))<1e-12
        # Numerical scalar nullcline roots at selected x values independently agree.
        for xv in [.1,.6,1.5]:
            for component,expected in [(0,xv/(.1+xv*xv)),(1,b/(.1+xv*xv))]:
                solved=brentq(lambda y:rhs(0,[xv,y],p)[component],0,10)
                assert abs(solved-expected)<1e-10
        baseline=integrate(b); tighter=integrate(b,end=1200,rtol=1e-10,atol=1e-12)
        assert baseline.y.min()>0 and tighter.y.min()>0
        ranges=np.ptp(baseline.y[:,baseline.t>=300],axis=1)
        longer=np.ptp(tighter.y[:,tighter.t>=900],axis=1)
        if b==.6:
            assert np.all(ranges>.1) and np.max(np.abs(ranges-longer))<1e-4
        else:
            assert np.max(ranges)<1e-5 and np.max(longer)<1e-5
        metrics[str(b)]={'equilibrium':z.tolist(),'residual':residual,'jacobian_max_error':error,
            'leading_real_eigenvalue':float(np.linalg.eigvals(jac(z,p)).real.max()),
            'retained_ranges':ranges.tolist(),'longer_tighter_ranges':longer.tolist()}
    trace=lambda b:np.trace(jac(eq(b),{'a':.1,'b':b}))
    crossings=[brentq(trace,.3,.6),brentq(trace,.6,.9)]
    analytic=[np.sqrt((1+s*np.sqrt(1-.8))/2-.1) for s in [-1,1]]
    assert np.allclose(crossings,analytic,atol=1e-10)
    report['crossings']=crossings; report['worked_metrics']=metrics
    slow=integrate(.4,end=1800,rtol=1e-10,atol=1e-12)
    early=np.ptp(slow.y[:,(slow.t>=300)&(slow.t<=600)],axis=1)
    late=np.ptp(slow.y[:,slow.t>=1500],axis=1)
    assert np.max(early)>1e-5 and np.max(late)<1e-7
    assert trace(.4)<0
    report['slow_transient']={'b':.4,'ranges_300_600':early.tolist(),'ranges_1500_1800':late.tolist()}
    # Reuse notebook periodic calls, then independently solve closure at every b.
    from generate_p4_clinic import PERIODIC
    from semtm0009 import continue_periodic_orbit
    scope['continue_periodic_orbit']=continue_periodic_orbit
    exec(PERIODIC,scope)
    assert np.all(scope['cycle_ok']) and np.all(scope['cycle_stable'])
    periodic=[]
    for i,b in enumerate(scope['cycle_b']):
        p={'a':.1,'b':b}
        def maximum(t,z): return rhs(t,z,p)[0]
        maximum.direction=-1
        ts=solve_ivp(lambda t,z:rhs(t,z,p),(0,1200),[.5,1.],method='LSODA',
            events=maximum,dense_output=True,rtol=1e-10,atol=1e-12)
        assert ts.success and len(ts.t_events[0])>10
        events=ts.t_events[0]; time_period=float(np.mean(np.diff(events[-10:])))
        start=ts.sol(events[-1]); guess=np.r_[start,np.log(time_period)]
        def shooting(u):
            T=np.exp(u[-1]); z=u[:2]
            result=solve_ivp(lambda t,z:rhs(t,z,p),(0,T),z,method='DOP853',rtol=1e-11,atol=1e-13)
            assert result.success
            return np.r_[result.y[:,-1]-z,rhs(0,z,p)[0]]
        correction=root(shooting,guess)
        assert correction.success and np.max(np.abs(correction.fun))<1e-8
        T=float(np.exp(correction.x[-1])); z=correction.x[:2]
        # Variational system yields an independent monodromy/Floquet calculation.
        def variational(t,u):
            return np.r_[rhs(t,u[:2],p),(jac(u[:2],p)@u[2:].reshape(2,2)).ravel()]
        orbit=solve_ivp(variational,(0,T),np.r_[z,np.eye(2).ravel()],
            t_eval=np.linspace(0,T,4001),method='DOP853',rtol=1e-11,atol=1e-13)
        assert orbit.success
        closure=float(np.linalg.norm(orbit.y[:2,-1]-z,np.inf)); assert closure<1e-7
        amplitude=np.ptp(orbit.y[:2],axis=1); assert np.all(amplitude>.1)
        multiplier=np.linalg.eigvals(orbit.y[2:,-1].reshape(2,2))
        neutral=np.argmin(np.abs(multiplier-1)); nontrivial=float(np.abs(np.delete(multiplier,neutral)[0]))
        assert abs(multiplier[neutral]-1)<1e-5 and nontrivial<1
        package_mu=scope['cycle_floquet'][i]
        package_nontrivial=float(np.abs(np.delete(package_mu,np.argmin(abs(package_mu-1)))[0]))
        assert abs(package_nontrivial-nontrivial)<1e-4
        assert abs(T-scope['cycle_T'][i])<1e-4 and abs(T-time_period)<1e-5
        assert np.max(np.abs(orbit.y[:2].min(axis=1)-scope['cycle_min'][i]))<.002
        assert np.max(np.abs(orbit.y[:2].max(axis=1)-scope['cycle_max'][i]))<.002
        periodic.append({'b':float(b),'corrected_period':float(scope['cycle_T'][i]),'independent_period':T,
            'time_domain_period':time_period,'closure_inf':closure,'ranges':amplitude.tolist(),
            'transverse_multiplier':nontrivial,'package_transverse_multiplier':package_nontrivial})
    report['periodic_checks']=periodic
    report['worked_models']={'toggle':{'hill_exponents':[2,2],'alpha2':3,'fold_alpha1':[2.70079363832299,3.5424074398289225]},'repressilator':{'hill':3,'basal':0,'linear_crossing':float(3*np.cbrt(2)),'periodic_samples':[10,8,6,5,4.2]},'FitzHugh_Nagumo':{'epsilon':.08,'currents':[0,.5,1.6],'longer_tighter':'executed notebook assertions'}}
    report['source_modules_sha256']={name:hashlib.sha256((ROOT/'scripts'/name).read_bytes()).hexdigest() for name in ['generate_p4_clinic.py','p4_worked_models.py','p4_concepts.py','assemble_p4.py','validate_p4_clinic.py']}
    report['checks']={'nullclines_roots_jacobians':'pass','stable_oscillatory_stable':'pass',
        'longer_tighter':'pass','all_periodic_samples':'pass','inline_export_parity':'pass',
        'isolated_inline_parity':'pass','slide_listing_cell_parity':'pass','private_answer_exclusion':'pass'}
    (ROOT/'validation'/(SLUG+'.json')).write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
