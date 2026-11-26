"""Generate executable instructor and scaffolded student practical notebooks."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETUP = """from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root
from scipy.signal import find_peaks
# from google.colab import drive
# drive.mount('/content/drive')  # Optional; keep commented for clean Colab.
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / 'python'))
from semtm0009 import (brusselator, find_equilibria, fitzhugh_nagumo,
    morris_lecar_bursting, numerical_jacobian, simulate, toggle_switch)
plt.rcParams['figure.dpi'] = 110
"""


def cell(kind: str, source: str, *, student_source: str | None = None) -> dict:
    identifier = hashlib.sha1(f"{kind}:{source}".encode()).hexdigest()[:12]
    metadata = {} if student_source is None else {"student_source": student_source}
    base = {"cell_type": kind, "metadata": metadata,
            "source": source.splitlines(True), "id": identifier}
    if kind == "code":
        base.update({"execution_count": None, "outputs": []})
    return base


def exercise(solution: str, scaffold: str) -> dict:
    """Create one solved cell with a runnable, focused student scaffold."""
    return cell("code", solution, student_source=scaffold)


def student(cells: list[dict]) -> list[dict]:
    result = []
    for item in cells:
        copy = dict(item)
        metadata = dict(item.get("metadata", {}))
        scaffold = metadata.pop("student_source", None)
        copy["metadata"] = metadata
        if scaffold is not None:
            copy["source"] = scaffold.splitlines(True)
        result.append(copy)
    return result


def practical1() -> list[dict]:
    protocol = "currents = [0.0, 0.5, 1.6]\nepsilon = 0.08\ninitial_state = [-1.0, -0.5]\ntimes = np.linspace(0, 160, 1601)\n"
    return [
        cell("markdown", "# Practical 1 — FitzHugh–Nagumo continuation\n\n**Scientific question:** as applied current changes, which equilibria exist, when are they locally stable, and what dynamics are realised from one matched initial state?\n"),
        cell("code", SETUP),
        cell("markdown", "## Model, variables, and matched protocol\nState order is $(v,w)$. Every comparison uses $\\varepsilon=0.08$, initial state $[-1.0,-0.5]$, LSODA, and $t\\in[0,160]$; only $I\\in\\{0.0,0.5,1.6\\}$ changes.\n"),
        cell("code", protocol),
        exercise(
            "fig, axes = plt.subplots(1,3,figsize=(12,3.5),sharex=True,sharey=True)\nsolutions={}\nfor ax,current in zip(axes,currents):\n    pars={'I':current,'epsilon':epsilon}; sol=simulate(fitzhugh_nagumo,initial_state,(0,160),pars,t_eval=times,method='LSODA'); solutions[current]=sol\n    ax.plot(times,sol.y[0]); ax.set(title=f'I={current:g}',xlabel='time')\naxes[0].set_ylabel('voltage-like state v'); plt.tight_layout(); plt.show()\n",
            protocol + "# TODO: simulate all currents with LSODA and plot v(t) on matched axes.\nsolutions={}\nfig,axes=plt.subplots(1,3,figsize=(12,3.5),sharex=True,sharey=True); plt.close(fig)\n"),
        cell("markdown", "## Progressive phase portraits\nBuild the evidence in order: state grid, normalized vector field, nullclines, equilibrium, then the already-computed trajectory.\n"),
        exercise(
            "fig,axes=plt.subplots(1,3,figsize=(12,3.7),sharex=True,sharey=True)\nv=np.linspace(-2.5,2.5,21); w=np.linspace(-1,2.2,17); vv,ww=np.meshgrid(v,w)\nfor ax,current in zip(axes,currents):\n    pars={'I':current,'epsilon':epsilon}; rates=np.array([fitzhugh_nagumo(0,state,pars) for state in np.c_[vv.ravel(),ww.ravel()]])\n    dv,dw=rates[:,0].reshape(vv.shape),rates[:,1].reshape(vv.shape); speed=np.hypot(dv,dw)\n    ax.quiver(vv,ww,dv/np.maximum(speed,1e-12),dw/np.maximum(speed,1e-12),alpha=.55)\n    curve=np.linspace(-2.5,2.5,500); ax.plot(curve,curve-curve**3/3+current,label='dv/dt=0'); ax.plot(curve,(curve+.7)/.8,label='dw/dt=0')\n    eq=find_equilibria(fitzhugh_nagumo,[[x,y] for x in v[::2] for y in w[::2]],pars)[0]; ax.scatter(*eq.state,c='tab:green' if eq.stable else 'tab:red',s=60,zorder=4)\n    sol=solutions[current]; ax.plot(sol.y[0],sol.y[1],c='black',lw=1.2); ax.set(xlim=(-2.5,2.5),ylim=(-1,2.2),xlabel='v',title=f'I={current:g}')\naxes[0].set_ylabel('w'); axes[0].legend(fontsize=8); plt.tight_layout(); plt.show()\n",
            "v=np.linspace(-2.5,2.5,21); w=np.linspace(-1,2.2,17); vv,ww=np.meshgrid(v,w)\n# TODO: for each current add normalized arrows, both nullclines, the validated\n# equilibrium, and its matching trajectory from `solutions`.\nfig,axes=plt.subplots(1,3,figsize=(12,3.7),sharex=True,sharey=True)\nfor ax,current in zip(axes,currents): ax.set(xlim=(-2.5,2.5),ylim=(-1,2.2),xlabel='v',title=f'I={current:g}')\naxes[0].set_ylabel('w'); plt.close(fig)\n"),
        cell("markdown", "## Equilibrium continuation and local stability\nThe continuation interval reaches $I=1.9$. The analytic equilibrium parameterisation avoids inventing connections across failed solves.\n"),
        exercise(
            "v_star=np.linspace(-2.15,2.15,900); I_branch=v_star**3/3+.25*v_star+.875; w_star=(v_star+.7)/.8; keep=(-.15<=I_branch)&(I_branch<=1.9)\nmax_real=[]; residual=[]\nfor v_eq,w_eq,current in zip(v_star[keep],w_star[keep],I_branch[keep]):\n    pars={'I':float(current),'epsilon':epsilon}; state=np.array([v_eq,w_eq]); residual.append(np.linalg.norm(fitzhugh_nagumo(0,state,pars),np.inf)); max_real.append(np.max(np.linalg.eigvals(numerical_jacobian(fitzhugh_nagumo,state,pars)).real))\nfig,axes=plt.subplots(2,1,sharex=True,figsize=(7,6)); axes[0].scatter(I_branch[keep],v_star[keep],c=np.where(np.array(max_real)<0,'tab:green','tab:red'),s=7); axes[1].plot(I_branch[keep],max_real); axes[1].axhline(0,c='black',ls='--'); axes[0].set_ylabel('equilibrium v*'); axes[1].set(xlabel='applied current I',ylabel='max Re(eigenvalue)',xlim=(-.15,1.9)); plt.tight_layout(); plt.show(); print('largest residual:',max(residual))\n",
            "v_star=np.linspace(-2.15,2.15,900); I_branch=v_star**3/3+.25*v_star+.875; w_star=(v_star+.7)/.8; keep=(-.15<=I_branch)&(I_branch<=1.9)\n# TODO: calculate residual and max real Jacobian eigenvalue at every retained\n# equilibrium; plot equilibrium v* and max Re(eigenvalue) against I.\nprint('continuation points available:',keep.sum())\n"),
        cell("markdown", "## Written interpretation\n**TODO:** identify where the maximum real part of the Jacobian eigenvalues crosses zero. For $I=0.0,0.5,1.6$, connect that local-stability evidence to the matched time trace and phase portrait. A trajectory alone does not establish an equilibrium bifurcation.\n"),
    ]


def practical2() -> list[dict]:
    return [
        cell("markdown", "# Practical 2 — Toggle switch and Brusselator\n\n**Scientific question:** how do equilibrium existence, local stability, and retained trajectory evidence answer different questions? These synthetic examples teach transferable methods without solving Coursework 2.\n"),
        cell("code", SETUP),
        cell("markdown", "## Toggle switch: model and worked condition\nUse $\\alpha_2=5$ and $\\beta=\\gamma=4$. Construct the phase portrait at $\\alpha_1=5$, then continue equilibria over $\\alpha_1\\in[1,8]$.\n"),
        cell("code", "toggle_pars={'alpha_1':5.0,'alpha_2':5.0,'beta':4.0,'gamma':4.0}\ntoggle_initials=([0.1,0.0],[0.0,0.1],[3.0,3.2],[3.2,3.0])\ntoggle_times=np.linspace(0,20,1001)\n"),
        exercise(
            "values=np.linspace(0,5.5,23); uu,vv=np.meshgrid(values,values); du=5/(1+vv**4)-uu; dv=5/(1+uu**4)-vv; speed=np.hypot(du,dv)\nfig,ax=plt.subplots(figsize=(6,5)); ax.quiver(uu,vv,du/np.maximum(speed,1e-12),dv/np.maximum(speed,1e-12),alpha=.55); fine=np.linspace(0,5.5,600); ax.plot(5/(1+fine**4),fine,label='du/dt=0'); ax.plot(fine,5/(1+fine**4),label='dv/dt=0')\nequilibria=find_equilibria(toggle_switch,[[u,v] for u in values[::2] for v in values[::2]],toggle_pars)\nfor eq in equilibria: ax.scatter(*eq.state,c='tab:green' if eq.stable else 'tab:red',s=70,zorder=4)\nfor initial in toggle_initials:\n    sol=simulate(toggle_switch,initial,(0,20),toggle_pars,t_eval=toggle_times,method='LSODA'); ax.plot(sol.y[0],sol.y[1],c='black',lw=1.1)\nax.set(xlabel='u',ylabel='v',xlim=(0,5.5),ylim=(0,5.5)); ax.legend(); plt.show(); [(eq.state,eq.classification,eq.residual_norm) for eq in equilibria]\n",
            "values=np.linspace(0,5.5,23); uu,vv=np.meshgrid(values,values)\n# TODO: add normalized arrows, both nullclines, three validated equilibria,\n# and trajectories from the four supplied matched initial states.\nfig,ax=plt.subplots(figsize=(6,5)); ax.set(xlabel='u',ylabel='v',xlim=(0,5.5),ylim=(0,5.5)); plt.close(fig)\n"),
        cell("markdown", "## Multi-seed toggle continuation\nUse validated high-$u$, intermediate, and high-$v$ seeds. Retain residuals and stability for accepted points; leave failures as gaps.\n"),
        exercise(
            "alpha_values=np.linspace(1,8,141); seed_specs={'high u':np.array([4.9,.02]),'intermediate':np.array([1.5,1.5]),'high v':np.array([.02,4.9])}; branches={}; centre=np.argmin(abs(alpha_values-5))\nfor label,seed in seed_specs.items():\n    states=np.full((len(alpha_values),2),np.nan); residuals=np.full(len(alpha_values),np.nan); stable=np.zeros(len(alpha_values),bool)\n    for indices in (range(centre,-1,-1),range(centre,len(alpha_values))):\n        guess=seed.copy()\n        for i in indices:\n            pars=toggle_pars|{'alpha_1':float(alpha_values[i])}; result=root(lambda z:toggle_switch(0,z,pars),guess); residual=np.linalg.norm(result.fun,np.inf); matched=np.linalg.norm(result.x-guess)<.35\n            if not (result.success and residual<1e-8 and matched and np.all(result.x>=-1e-8)): break\n            states[i]=result.x; residuals[i]=residual; guess=result.x; stable[i]=np.max(np.linalg.eigvals(numerical_jacobian(toggle_switch,result.x,pars)).real)<-1e-7\n    branches[label]=(states,residuals,stable)\nfor label,(states,residuals,stable) in branches.items():\n    valid=np.isfinite(states[:,0]); plt.plot(np.where(valid&stable,alpha_values,np.nan),np.where(valid&stable,states[:,0],np.nan),label=label); plt.plot(np.where(valid&~stable,alpha_values,np.nan),np.where(valid&~stable,states[:,0],np.nan),ls='--')\nplt.xlabel('alpha_1'); plt.ylabel('equilibrium u*'); plt.legend(); plt.show(); print({k:np.nanmax(v[1]) for k,v in branches.items()})\n",
            "alpha_values=np.linspace(1,8,141); seed_specs={'high u':np.array([4.9,.02]),'intermediate':np.array([1.5,1.5]),'high v':np.array([.02,4.9])}; centre=np.argmin(abs(alpha_values-5))\n# TODO: validate each seed at alpha_1=5, then sweep downward and upward;\n# accept residual < 1e-8, compute max-Re stability, and preserve gaps.\nbranches={}; print('seeds:',list(seed_specs),'centre alpha_1:',alpha_values[centre])\n"),
        cell("markdown", "## Brusselator: matched comparison\nUse $a=1$, initial state $[1.2,2.0]$, LSODA, $t\\in[0,80]$, and common axes. Compare only $b=1.5$ and $b=2.5$. The analytic equilibrium is $(x^*,y^*)=(1,b)$.\n"),
        cell("code", "brusselator_initial=[1.2,2.0]\nbrusselator_times=np.linspace(0,80,1601)\nb_values=[1.5,2.5]\n"),
        exercise(
            "fig,axes=plt.subplots(2,2,figsize=(11,7),sharex='row',sharey='row'); brusselator_solutions={}\nfor col,b in enumerate(b_values):\n    pars={'a':1.0,'b':b}; sol=simulate(brusselator,brusselator_initial,(0,80),pars,t_eval=brusselator_times,method='LSODA'); brusselator_solutions[b]=sol; axes[0,col].plot(sol.y[0],sol.y[1]); axes[0,col].scatter(1,b,c='tab:green' if b<2 else 'tab:red'); axes[0,col].set_title(f'b={b}'); axes[1,col].plot(brusselator_times,sol.y[0]); axes[1,col].axvspan(0,30,color='.9')\naxes[0,0].set_ylabel('y'); axes[1,0].set_ylabel('x(t)'); axes[1,0].set_xlabel('time'); axes[1,1].set_xlabel('time'); plt.tight_layout(); plt.show()\n",
            "# TODO: simulate both b values with the matched protocol. Plot phase\n# trajectories plus (1,b), then full and retained x(t) on common axes.\nbrusselator_solutions={}; fig,axes=plt.subplots(2,2,figsize=(11,7),sharex='row',sharey='row'); plt.close(fig)\n"),
        exercise(
            "b_grid=np.linspace(.5,3.5,241); max_real=[]; residual=[]\nfor b in b_grid:\n    pars={'a':1.0,'b':float(b)}; eq=np.array([1.0,b]); residual.append(np.linalg.norm(brusselator(0,eq,pars),np.inf)); max_real.append(np.max(np.linalg.eigvals(numerical_jacobian(brusselator,eq,pars)).real))\nfig,axes=plt.subplots(2,1,sharex=True,figsize=(7,6)); axes[0].plot(b_grid,b_grid); axes[1].plot(b_grid,max_real); axes[1].axhline(0,c='black')\nfor ax in axes: ax.axvline(2,c='tab:orange',ls='--')\naxes[0].set_ylabel('equilibrium y*=b'); axes[1].set(xlabel='b',ylabel='max Re(eigenvalue)'); plt.show(); print('max residual:',max(residual))\n",
            "b_grid=np.linspace(.5,3.5,241)\n# TODO: plot analytic y*=b and its maximum real Jacobian eigenvalue;\n# verify residuals and mark b=2 as the stability boundary.\nprint('continuation grid:',b_grid.min(),b_grid.max(),len(b_grid))\n"),
        cell("markdown", "## Supported conclusion and Coursework 2 boundary\n**TODO:** state separately what residuals establish about equilibrium existence, what the eigenvalue crossing at $b=2$ establishes about local stability, and what the retained $b=2.5$ series establishes about sustained oscillation. These synthetic results do not analyse assessed data, supplied papers, or Coursework 2 tasks.\n"),
    ]


def practical3() -> list[dict]:
    protocol = "times=np.linspace(0,1800,9001)\ninitial_state=[-55.0,0.05,0.0]\npars={'applied_current':92.0,'phi':0.04,'slow_rate':0.004,'adaptation_gain':18.0}\nsol=simulate(morris_lecar_bursting,initial_state,(0,1800),pars,t_eval=times,method='LSODA')\n"
    return [
        cell("markdown", "# Practical 3 — Neuronal bursting diagnostics\n\n**Scientific question:** what evidence distinguishes fast spikes, a slow envelope, and the explicit adaptation state? Burst identification stays descriptive unless peak and interval diagnostics support it.\n"),
        cell("code", SETUP),
        cell("markdown", "## Canonical model and protocol\nState order is $(V,w,a)$: voltage, gate, and adaptation current. Use $I=92$, $\\phi=0.04$, adaptation gain 18, slow rate 0.004, initial state $[-55,0.05,0]$, LSODA, and $t\\in[0,1800]$.\n"),
        cell("code", protocol),
        exercise(
            "fig,axes=plt.subplots(3,1,figsize=(10,7),sharex=True)\nfor ax,series,label in zip(axes,sol.y,['V (mV)','gate w','adaptation a']): ax.plot(times,series); ax.set_ylabel(label)\naxes[-1].set_xlabel('time'); plt.tight_layout(); plt.show()\n",
            "fig,axes=plt.subplots(3,1,figsize=(10,7),sharex=True)\n# TODO: plot V, w, and a on three aligned axes with distinct labels.\nfor ax,label in zip(axes,['V (mV)','gate w','adaptation a']): ax.set_ylabel(label)\naxes[-1].set_xlabel('time'); plt.close(fig)\n"),
        cell("markdown", "## Retained window and spike-level zoom\nTreat $0\\le t<600$ as transient and retain $600\\le t\\le1800$. Zoom to $900\\le t\\le1150$ without changing the simulation.\n"),
        exercise(
            "retained=times>=600; zoom=(times>=900)&(times<=1150); fig,axes=plt.subplots(2,1,figsize=(10,5)); axes[0].plot(times,sol.y[0]); axes[0].axvspan(0,600,color='.9'); axes[1].plot(times[zoom],sol.y[0,zoom]); axes[0].set_ylabel('V (mV)'); axes[1].set(xlabel='time',ylabel='V (mV)'); plt.tight_layout(); plt.show()\n",
            "retained=times>=600; zoom=(times>=900)&(times<=1150)\n# TODO: show the transient/retained split and a spike-level voltage zoom.\nprint('retained samples:',retained.sum(),'zoom samples:',zoom.sum())\n"),
        cell("markdown", "## Peak and interspike-interval evidence\nDetect retained voltage peaks with prominence 20 mV and minimum separation 8 samples; report the definition beside the plot.\n"),
        exercise(
            "retained_times=times[retained]; retained_voltage=sol.y[0,retained]; peaks,_=find_peaks(retained_voltage,prominence=20,distance=8); peak_times=retained_times[peaks]; intervals=np.diff(peak_times); fig,axes=plt.subplots(2,1,figsize=(10,6)); axes[0].plot(retained_times,retained_voltage); axes[0].scatter(peak_times,retained_voltage[peaks],c='tab:orange'); axes[1].plot(peak_times[1:],intervals,'o-'); axes[0].set_ylabel('V (mV)'); axes[1].set(xlabel='time of later peak',ylabel='interspike interval'); plt.tight_layout(); plt.show(); print('peaks:',len(peaks),'ISI range:',(intervals.min(),intervals.max()))\n",
            "retained_times=times[retained]; retained_voltage=sol.y[0,retained]\n# TODO: find peaks with prominence=20 and distance=8; mark them and plot ISIs.\npeaks=np.array([],dtype=int); intervals=np.array([]); print('peak diagnostic scaffold ready')\n"),
        cell("markdown", "## Keep unlike variables on separate aligned axes\n$V(t)$ and $a(t)$ have different meanings and scales. Alignment preserves timing; separate axes avoid implying common units. The $V$–$w$ projection answers a phase-geometry question.\n"),
        exercise(
            "fig,axes=plt.subplots(2,1,figsize=(10,5),sharex=True); axes[0].plot(times,sol.y[0]); axes[1].plot(times,sol.y[2],c='tab:orange'); axes[0].set_ylabel('V (mV)'); axes[1].set(xlabel='time',ylabel='adaptation a'); plt.show(); plt.figure(figsize=(6,4)); plt.plot(sol.y[0,retained],sol.y[1,retained],lw=.8); plt.xlabel('V (mV)'); plt.ylabel('gate w'); plt.show()\n",
            "# TODO: aligned but separate V(t) and a(t) axes, then retained V-w phase projection.\nfig,axes=plt.subplots(2,1,figsize=(10,5),sharex=True); plt.close(fig)\n"),
        cell("markdown", "## Matched slow-rate experiment\nCompare 0.004 with 0.008: voltage against voltage and adaptation against adaptation. Hold all other settings fixed and use the same retained interval and axes.\n"),
        exercise(
            "fast_pars=pars|{'slow_rate':0.008}; fast=simulate(morris_lecar_bursting,initial_state,(0,1800),fast_pars,t_eval=times,method='LSODA'); fig,axes=plt.subplots(2,2,figsize=(12,6),sharex=True,sharey='row')\nfor col,(rate,current) in enumerate(((.004,sol),(.008,fast))):\n    axes[0,col].plot(times[retained],current.y[0,retained]); axes[1,col].plot(times[retained],current.y[2,retained],c='tab:orange'); axes[0,col].set_title(f'slow rate={rate:.3f}')\n    rate_peaks,_=find_peaks(current.y[0,retained],prominence=20,distance=8); rate_isi=np.diff(times[retained][rate_peaks]); print(rate,'peaks',len(rate_peaks),'mean ISI',rate_isi.mean(),'a range',(current.y[2,retained].min(),current.y[2,retained].max()))\naxes[0,0].set_ylabel('V (mV)'); axes[1,0].set_ylabel('adaptation a'); axes[1,0].set_xlabel('time'); axes[1,1].set_xlabel('time'); plt.tight_layout(); plt.show()\n",
            "fast_pars=pars|{'slow_rate':0.008}\n# TODO: simulate with the same initial state, solver, interval, and sample times;\n# compare retained V with V and a with a; report peak count, mean ISI, and a range.\nfig,axes=plt.subplots(2,2,figsize=(12,6),sharex=True,sharey='row'); plt.close(fig)\n"),
        cell("markdown", "## Defensible claim\n**TODO:** state separately whether slow rate altered (a) fast-spike timing, using peak/interval evidence, and (b) the slow envelope/adaptation trajectory. Describe visible clustering; do not infer mechanism from clustering alone.\n"),
    ]


def practicals() -> dict[str, list[dict]]:
    return {"practical1-continuation-neurons": practical1(),
            "practical2-continuation-systems": practical2(),
            "practical3-neuronal-bursting": practical3()}


def main() -> None:
    for slug,cells in practicals().items():
        for audience,content in (("instructor",cells),("student",student(cells))):
            path=ROOT/"notebooks"/audience/f"{slug}.ipynb"; path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(json.dumps({"cells":content,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3.12"}},"nbformat":4,"nbformat_minor":5},indent=1)+"\n")


if __name__ == "__main__":
    main()
