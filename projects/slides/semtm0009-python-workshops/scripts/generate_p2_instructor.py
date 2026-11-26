"""Generate the canonical P2 instructor notebook; legacy practicals stay intact."""
from __future__ import annotations
from pathlib import Path
import nbformat

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'notebooks/instructor/p2-genetic-switches-oscillators-transfer.ipynb'

def md(identifier, source, *tags):
    cell = nbformat.v4.new_markdown_cell(source)
    cell['id'] = identifier
    cell['metadata']['tags'] = list(tags)
    return cell

def code(identifier, source, *tags):
    cell = nbformat.v4.new_code_cell(source)
    cell['id'] = identifier
    cell['metadata']['tags'] = list(tags)
    return cell

def build_notebook():
    cells = [
        md('p2-title', '''# P2 — genetic switches, oscillators, and transfer

**Instructor notebook · 90–120 minutes.** The same workflow is applied to a two-gene toggle, a three-gene repression ring, and a Brusselator transfer. All states and time are dimensionless. Predictions precede results. The Brusselator answers are complete here; the deck pauses for student work before its debrief.

**Circuit caveat:** Gardner et al. (2000) introduced a synthetic genetic toggle; Elowitz and Leibler (2000) built a repressilator. The ODEs below are simplified teaching models, especially the three-protein repressilator, and are not fits to either experiment.

Sources: [Gardner et al.](https://doi.org/10.1038/35002131), [Elowitz and Leibler](https://doi.org/10.1038/35002125).''', 'instructor-only'),
        md('p2-setup-note', '''## Setup and output

In Colab, install the reviewed full Git commit of `pySEMTM0009`. Local execution uses this workshop checkout when the installed package is absent. The figure renderer defaults to both inline display and identical PNG previews plus PDF exports.'''),
        code('p2-colab-install', '''import subprocess, sys
PACKAGE_GIT_REF = "4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee"
try:
    import google.colab  # noqa: F401
except ImportError:
    IN_COLAB = False
else:
    IN_COLAB = True
if IN_COLAB:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q",
        f"git+https://github.com/DRAGGON-Lab/pySEMTM0009.git@{PACKAGE_GIT_REF}"])
else:
    print("Local execution: installation skipped")''', 'colab-setup'),
        code('p2-imports', '''from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root, brentq
from scipy.signal import find_peaks
ROOT = Path.cwd()
try:
    import semtm0009
except ModuleNotFoundError:
    sys.path.insert(0, str(ROOT / "python"))
    import semtm0009
from semtm0009 import (toggle_switch, repressilator, brusselator, simulate,
    find_equilibria, numerical_jacobian, continue_periodic_orbit,
    configure_figure_output, d_purple, d_green, d_orange, d_red)
FIGURE_OUTPUT_MODE = "both"  # "inline", "files", or "both"
render_figure = configure_figure_output(FIGURE_OUTPUT_MODE, ROOT / "figures/generated")
print("Package:", semtm0009.__file__)''', 'figure-configuration'),
        md('p2-lecture-toggle-bridge', r'''### From Lecture 4 to the practical toggle

Lecture 4 models mutually repressing protein levels $p_1,p_2$ with inducers
$i_1,i_2$ after a steady-mRNA approximation:

\[ \begin{aligned}
\dot p_1&=\frac{\alpha_1}{1+\left(p_2/(1+i_2)\right)^\beta}-p_1,\\
\dot p_2&=\frac{\alpha_2}{1+\left(p_1/(1+i_1)\right)^\gamma}-p_2.
\end{aligned} \]

An inducer reduces the effective repression by its associated protein. In the
worked practical we set $i_1=i_2=0$, rename $u=p_1$, $v=p_2$, and retain the
lecture's dimensionless Hill-repression form. The later optional intervention
sets $\alpha_2=0$ for a stated duration; it is an idealised production shutoff,
not the lecture's inducer protocol. Source: SEMTM0009 Lecture 4, pp. 30--41.'''),
        md('p2-toggle-model', r'''## 1. Toggle: from circuit to one local rate

Two genes **mutually repress** each other: protein $u$ inhibits production of $v$, and $v$ inhibits production of $u$. The dimensionless teaching model is

\[ \begin{aligned}
\dot u &= \frac{\alpha_1}{1+v^\beta}-u,\\
\dot v &= \frac{\alpha_2}{1+u^\gamma}-v.
\end{aligned} \]

The state is $[u,v]$; $\alpha_1,\alpha_2$ are maximum production rates, and $\beta,\gamma$ are cooperativity exponents. At $\alpha_1=\alpha_2=5$ and $\beta=\gamma=4$, predict whether both high-expression states can coexist. A single vector-field evaluation gives a local arrow, not a full trajectory.'''),
        code('p2-toggle-one-state', '''toggle_pars = dict(alpha_1=5., alpha_2=5., beta=4., gamma=4.)
state = np.array([1., 2.])
rate = toggle_switch(0., state, toggle_pars)
print("state", state, "rate", rate)
assert np.allclose(rate, [5/17-1, 5/2-2])'''),
        md('p2-toggle-dynamics', '''### Matched simulation and phase portrait

Hold model, parameters, solver, duration, sampling, and axes fixed. Change only the initial state. Build the portrait progressively: sampled states, directions, nullclines, validated roots, then trajectories.'''),
        code('p2-toggle-timeseries', '''toggle_initials = [(0.1,0.), (0.,0.1), (3.,3.2), (3.2,3.)]
toggle_times = np.linspace(0, 30, 1201)
toggle_solutions = [simulate(toggle_switch, initial, (0,30), toggle_pars,
    t_eval=toggle_times, method="LSODA") for initial in toggle_initials]
fig, axes = plt.subplots(1, 2, figsize=(9,3.5), sharex=True, sharey=True, layout="constrained")
for solution, initial, colour in zip(toggle_solutions, toggle_initials,
                                     [d_purple,d_green,d_orange,d_red]):
    axes[0].plot(toggle_times, solution.y[0], color=colour, label=str(initial))
    axes[1].plot(toggle_times, solution.y[1], color=colour)
for ax in axes: ax.set_xlabel("dimensionless time")
axes[0].set(ylabel="u (dimensionless)", title="u(t)")
axes[1].set(title="v(t)")
axes[0].legend(fontsize=7, frameon=False)
render_figure(fig, "p2-toggle-timeseries")''', 'slide-figure-p2-toggle-timeseries'),
        md('p2-toggle-nullclines', r'''At equilibrium both rates vanish. The analytic nullclines are

\[ \begin{aligned}
\dot u=0&\iff u=\frac{\alpha_1}{1+v^\beta},\\
\dot v=0&\iff v=\frac{\alpha_2}{1+u^\gamma}.
\end{aligned} \]

The numerical zero contours of the same vector field should overlay these curves. An intersection is only a candidate until its residual is checked.'''),
        code('p2-toggle-phase', '''grid = np.linspace(0,5.4,19)
U,V = np.meshgrid(grid,grid)
DU = toggle_pars["alpha_1"]/(1+V**4)-U
DV = toggle_pars["alpha_2"]/(1+U**4)-V
fine = np.linspace(0,5.4,500)
guesses = [(u,v) for u in np.linspace(0,5.2,8) for v in np.linspace(0,5.2,8)]
toggle_roots = [eq for eq in find_equilibria(toggle_switch, guesses, toggle_pars)
                if np.all(eq.state >= 0)]
toggle_roots.sort(key=lambda eq:eq.state[0])
assert len(toggle_roots)==3 and sum(eq.stable for eq in toggle_roots)==2
assert max(eq.residual_norm for eq in toggle_roots)<1e-8
assert np.max(np.abs(toggle_switch(0,[5/(1+2**4),2],toggle_pars)[0]))<1e-12
assert np.max(np.abs(toggle_switch(0,[2,5/(1+2**4)],toggle_pars)[1]))<1e-12
for stage, stem in enumerate(["p2-toggle-grid", "p2-toggle-arrows",
                              "p2-toggle-nullclines", "p2-toggle-roots",
                              "p2-toggle-trajectories"],1):
    fig, ax = plt.subplots(figsize=(5.4,4.6), layout="constrained")
    if stage==1:
        ax.scatter(U,V,s=8,color=d_purple,alpha=.55)
    else:
        speed=np.hypot(DU,DV)
        ax.quiver(U,V,DU/np.maximum(speed,1e-12),DV/np.maximum(speed,1e-12),
                  color=d_purple,alpha=.5)
    if stage>=3:
        ax.plot(5/(1+fine**4),fine,color=d_orange,label=r"analytic $\\dot u=0$")
        ax.plot(fine,5/(1+fine**4),color=d_green,label=r"analytic $\\dot v=0$")
        ax.contour(U,V,DU,[0],colors=[d_orange],linestyles=":")
        ax.contour(U,V,DV,[0],colors=[d_green],linestyles=":")
    if stage>=4:
        for eq in toggle_roots:
            ax.scatter(*eq.state,s=80,marker="o" if eq.stable else "x",
                       color=d_green if eq.stable else d_red,zorder=5)
    if stage>=5:
        for solution, initial, colour in zip(toggle_solutions,toggle_initials,
                                             [d_purple,d_green,d_orange,d_red]):
            ax.plot(*solution.y,color=colour,lw=1.6)
            ax.scatter(*initial,color=colour,s=18)
    ax.set(xlim=(0,5.4),ylim=(0,5.4),xlabel="u (dimensionless)",
           ylabel="v (dimensionless)",title=f"Phase portrait: step {stage}")
    if stage>=3: ax.legend(fontsize=7,frameon=False,loc="upper right")
    render_figure(fig,stem)
print([(np.round(eq.state,6),eq.classification,eq.residual_norm) for eq in toggle_roots])''', 'slide-figure-p2-toggle-phase'),
        md('p2-toggle-stability', r'''### Stability and attraction basins

The Jacobian is

\[ \begin{aligned}
J(u,v)&=\begin{bmatrix}-1&-\alpha_1\beta v^{\beta-1}/(1+v^\beta)^2\\
-\alpha_2\gamma u^{\gamma-1}/(1+u^\gamma)^2&-1\end{bmatrix}.
\end{aligned} \]

Check analytic and central-difference Jacobians at all three roots. Negative real eigenvalues identify local attraction; a saddle has one eigenvalue of each sign. Basin membership is demonstrated by integration from several initial states.'''),
        code('p2-toggle-basins', '''def toggle_jac(state, p):
    u,v=state
    return np.array([[-1.,-p["alpha_1"]*p["beta"]*v**(p["beta"]-1)/(1+v**p["beta"])**2],
                     [-p["alpha_2"]*p["gamma"]*u**(p["gamma"]-1)/(1+u**p["gamma"])**2,-1.]])
for eq in toggle_roots:
    assert np.max(np.abs(toggle_jac(eq.state,toggle_pars)-numerical_jacobian(
        toggle_switch,eq.state,toggle_pars)))<1e-6
    print(np.round(eq.state,6), np.round(eq.eigenvalues,6), eq.classification)
basin_indices=[]
for sol in toggle_solutions:
    distances=[np.linalg.norm(sol.y[:,-1]-eq.state) for eq in toggle_roots]
    assert min(distances)<2e-4 and toggle_roots[int(np.argmin(distances))].stable
    basin_indices.append(int(np.argmin(distances)))
assert len(set(basin_indices))==2
fig,ax=plt.subplots(figsize=(5.5,4.6),layout="constrained")
for sol,initial,colour in zip(toggle_solutions,toggle_initials,[d_purple,d_green,d_orange,d_red]):
    ax.plot(*sol.y,color=colour,label=str(initial)); ax.scatter(*initial,color=colour,s=22)
for eq in toggle_roots:
    ax.scatter(*eq.state,color=d_green if eq.stable else d_red,
               marker="o" if eq.stable else "x",s=90,zorder=5)
ax.set(xlim=(0,5.4),ylim=(0,5.4),xlabel="u (dimensionless)",
       ylabel="v (dimensionless)",title="Two attraction basins")
ax.legend(title="initial [u,v]",fontsize=7,frameon=False)
render_figure(fig,"p2-toggle-basins")''', 'slide-figure-p2-toggle-basins'),
        md('p2-toggle-continuation', r'''### Follow all three branches in production rate

At fixed $\alpha_2=5$, change $\alpha_1$ over $[1,8]$. Start each branch at a validated root for $\alpha_1=5$; predict from the previous point and accept only a nearby low-residual correction. Failed corrections remain gaps. A grid map then asks a different question: how many stable equilibria occur at each sampled parameter pair?'''),
        code('p2-toggle-branches', '''alpha_grid=np.linspace(1,8,141)
centre=np.argmin(abs(alpha_grid-5))
branches={}
for label,eq in zip(["high v","saddle","high u"],toggle_roots):
    states=np.full((len(alpha_grid),2),np.nan)
    residual=np.full(len(alpha_grid),np.nan)
    stable=np.zeros(len(alpha_grid),bool)
    for indices in (range(centre,-1,-1),range(centre+1,len(alpha_grid))):
        guess=eq.state.copy()
        for i in indices:
            pars={**toggle_pars,"alpha_1":float(alpha_grid[i])}
            result=root(lambda z:toggle_switch(0,z,pars),guess)
            error=np.linalg.norm(result.fun,np.inf)
            if not (result.success and error<1e-8 and
                    np.linalg.norm(result.x-guess)<.4 and np.all(result.x>=0)):
                break
            states[i],residual[i]=result.x,error
            stable[i]=np.max(np.linalg.eigvals(toggle_jac(result.x,pars)).real)<-1e-7
            guess=result.x
    branches[label]=(states,residual,stable)
fig,(ax,ar)=plt.subplots(2,1,figsize=(7,5.3),sharex=True,layout="constrained",
                         gridspec_kw={"height_ratios":[3,1]})
for label,(states,residual,stable) in branches.items():
    color={"high v":d_green,"saddle":d_red,"high u":d_purple}[label]
    valid=np.isfinite(states[:,0])
    ax.plot(np.where(valid&stable,alpha_grid,np.nan),
            np.where(valid&stable,states[:,0],np.nan),color=color,label=label)
    ax.plot(np.where(valid&~stable,alpha_grid,np.nan),
            np.where(valid&~stable,states[:,0],np.nan),color=color,ls="--")
    ar.scatter(alpha_grid[valid],residual[valid],s=3,color=color)
ax.set(ylabel="equilibrium u* (dimensionless)",title="Fixed alpha2=5; solid stable, dashed unstable")
ar.set(xlabel="alpha1 (dimensionless)",ylabel="residual (inf norm)",yscale="log",ylim=(1e-17,1e-7))
ax.legend(frameon=False,fontsize=8)
render_figure(fig,"p2-toggle-branches")
print({key:int(np.isfinite(value[0][:,0]).sum()) for key,value in branches.items()})''', 'slide-figure-p2-toggle-branches'),
        code('p2-toggle-map', '''# Scalar reduction: v=alpha2/(1+u^gamma). Bracket every positive root.
def scalar_toggle_roots(alpha1,alpha2,beta=4.,gamma=4.):
    xs=np.linspace(0,max(10.,alpha1+1),1001)
    def f(u): return alpha1/(1+(alpha2/(1+u**gamma))**beta)-u
    values=f(xs)
    roots=[]
    for j in range(len(xs)-1):
        if values[j]*values[j+1]<0:
            u=brentq(f,xs[j],xs[j+1]); v=alpha2/(1+u**gamma)
            if np.linalg.norm(toggle_switch(0,[u,v],dict(alpha_1=alpha1,
                    alpha_2=alpha2,beta=beta,gamma=gamma)),np.inf)<1e-8:
                roots.append(np.array([u,v]))
    return roots
map_axis=np.linspace(.5,8,51)
root_counts=np.zeros((len(map_axis),len(map_axis)),int)
stable_counts=np.zeros_like(root_counts)
for iy,a2 in enumerate(map_axis):
    for ix,a1 in enumerate(map_axis):
        pars=dict(alpha_1=a1,alpha_2=a2,beta=4.,gamma=4.)
        roots=scalar_toggle_roots(a1,a2)
        root_counts[iy,ix]=len(roots)
        stable_counts[iy,ix]=sum(np.max(np.linalg.eigvals(toggle_jac(r,pars)).real)<-1e-7 for r in roots)
assert root_counts[np.argmin(abs(map_axis-5)),np.argmin(abs(map_axis-5))]==3
assert root_counts[0,0]==1 and stable_counts[0,0]==1
fig,axes=plt.subplots(1,2,figsize=(9.5,4.2),layout="constrained")
from matplotlib.colors import ListedColormap,BoundaryNorm
cmap=ListedColormap(["#eee8f6",d_green,d_orange,d_purple]); norm=BoundaryNorm([-.5,.5,1.5,2.5,3.5],4)
for ax,data,title in zip(axes,[root_counts,stable_counts],
                          ["number of equilibria","number of stable equilibria"]):
    image=ax.imshow(data,origin="lower",extent=[map_axis[0],map_axis[-1],map_axis[0],map_axis[-1]],
                    interpolation="nearest",cmap=cmap,norm=norm,aspect="equal")
    ax.set(xlabel="alpha1 (dimensionless)",ylabel="alpha2 (dimensionless)",title=title)
    ax.plot(5,5,"kx",ms=8)
fig.colorbar(image,ax=axes,ticks=[0,1,2,3],shrink=.7,label="sampled count")
render_figure(fig,"p2-toggle-parameter-map")
print("sampled 3-root/2-attractor pairs:",int(np.sum((root_counts==3)&(stable_counts==2))))''', 'slide-figure-p2-toggle-map'),
        md('p2-map-caveat', '''The color transitions in this finite grid are **numerical estimates of regime boundaries**. Grid spacing and bracketing resolution limit their location. Count and stability have the same parameter pair and model, but answer different questions.'''),
        md('p2-rep-circuit', r'''## 2. From toggle to repressilator: change the wiring

Adding a third gene also **rewires** mutual repression into the cyclic ring $p_1\dashv p_2\dashv p_3\dashv p_1$. One protein-like state per gene gives

\[ \begin{aligned}
\dot p_1&=\frac{\alpha}{1+p_3^n}+b_0-p_1,\\
\dot p_2&=\frac{\alpha}{1+p_1^n}+b_0-p_2,\\
\dot p_3&=\frac{\alpha}{1+p_2^n}+b_0-p_3.
\end{aligned} \]

Here $n=3$ and $b_0=0$. Three-state dynamics require a 3D state-space view or 2D projections; two nullcline **curves** do not describe the full geometry. Predict whether weak or strong production is more likely to oscillate.'''),
        code('p2-rep-one-state', '''rep_base=dict(alpha=10.,hill=3.,basal=0.)
rep_state=np.array([1.,2.,3.])
print("state",rep_state,"rate",repressilator(0.,rep_state,rep_base))
assert np.allclose(repressilator(0.,rep_state,rep_base),[10/28-1,10/2-2,10/9-3])'''),
        code('p2-rep-timeseries', '''rep_times=np.linspace(0,240,4801)
rep_initial=[.2,1.3,2.1]
rep_solutions={a:simulate(repressilator,rep_initial,(0,240),{**rep_base,"alpha":a},
                          t_eval=rep_times,method="LSODA") for a in [1.,10.]}
assert np.ptp(rep_solutions[1.].y[0,rep_times>=60])<1e-3
assert np.ptp(rep_solutions[10.].y[0,rep_times>=60])>2
fig,axes=plt.subplots(1,2,figsize=(10,3.7),sharex=True,sharey=True,layout="constrained")
for ax,(alpha,sol) in zip(axes,rep_solutions.items()):
    for y,label,color in zip(sol.y,["p1","p2","p3"],[d_purple,d_green,d_orange]):
        ax.plot(rep_times,y,label=label,color=color,lw=1.3)
    ax.set(xlabel="dimensionless time",title=f"alpha={alpha}",xlim=(0,40))
axes[0].set_ylabel("scaled protein (dimensionless)");axes[1].legend(frameon=False)
render_figure(fig,"p2-repressilator-timeseries")''', 'slide-figure-p2-rep-timeseries'),
        code('p2-rep-space', '''fig=plt.figure(figsize=(9,4.2),layout="constrained")
ax3=fig.add_subplot(121,projection="3d")
ax2=fig.add_subplot(122)
for a,color in [(1.,d_green),(10.,d_purple)]:
    sol=rep_solutions[a]
    keep=rep_times>=60
    ax3.plot(*sol.y[:,keep],color=color,lw=.9,label=f"alpha={a}")
    ax2.plot(sol.y[0,keep],sol.y[1,keep],color=color,lw=1,label=f"alpha={a}")
ax3.set(xlabel="p1",ylabel="p2",zlabel="p3",title="3D retained trajectory")
ax2.set(xlabel="p1 (dimensionless)",ylabel="p2 (dimensionless)",title="2D projection")
ax2.legend(frameon=False)
render_figure(fig,"p2-repressilator-state-space")''', 'slide-figure-p2-rep-space'),
        md('p2-rep-stability', r'''### Equilibrium and stability sweep

The symmetric equilibrium satisfies

\[ \begin{aligned}
p^*&=\frac{\alpha}{1+(p^*)^3},\\
\alpha&=p^*\left(1+(p^*)^3\right).
\end{aligned} \]

Find it numerically and check the three Jacobian eigenvalues. The sign of their maximum real part gives **local equilibrium stability**. It does not alone establish the global orbit structure.'''),
        code('p2-rep-sweep', '''alpha_values=np.linspace(.5,16,156)
rep_eq=[];rep_max=[];rep_res=[]
for a in alpha_values:
    p=brentq(lambda z:z*(1+z**3)-a,0,max(a,1)+1)
    point=np.repeat(p,3); pars={**rep_base,"alpha":float(a)}
    rep_eq.append(p)
    rep_res.append(np.linalg.norm(repressilator(0,point,pars),np.inf))
    rep_max.append(np.max(np.linalg.eigvals(numerical_jacobian(repressilator,point,pars)).real))
rep_eq=np.array(rep_eq);rep_max=np.array(rep_max)
fig,axes=plt.subplots(2,1,figsize=(6.6,5),sharex=True,layout="constrained")
axes[0].plot(alpha_values,rep_eq,color=d_purple)
axes[0].set_ylabel("symmetric p* (dimensionless)")
axes[1].plot(alpha_values,rep_max,color=d_orange)
axes[1].axhline(0,color="black",ls=":")
axes[1].set(xlabel="alpha (dimensionless)",ylabel="max Re(eigenvalue)")
render_figure(fig,"p2-repressilator-equilibrium-sweep")
print("max equilibrium residual",max(rep_res))
for a in [1.,10.]:
    p=brentq(lambda z:z*(1+z**3)-a,0,a+1)
    eig=np.linalg.eigvals(numerical_jacobian(repressilator,[p]*3,{**rep_base,"alpha":a}))
    print(a,"p*=",p,"eigenvalues=",eig)''', 'slide-figure-p2-rep-sweep'),
        code('p2-rep-amplitude-sweep', '''# Matched alpha sweep. Near onset, finite-window behaviour can remain unresolved.
alpha_dynamics=np.linspace(1,16,31)
dynamics_t=np.linspace(0,240,2401)
dynamics_keep=dynamics_t>=120
retained_amplitude=[]; sweep_period=[]; sweep_frequency=[]; sweep_status=[]
sweep_solutions={}
for a in alpha_dynamics:
    sol=simulate(repressilator,rep_initial,(0,240),{**rep_base,"alpha":float(a)},
                 t_eval=dynamics_t,method="LSODA")
    sweep_solutions[float(a)]=sol
    signal_a=sol.y[0,dynamics_keep]
    full_range=float(np.ptp(signal_a))
    half=len(signal_a)//2
    ranges=(np.ptp(signal_a[:half]),np.ptp(signal_a[half:]))
    candidate_peaks,_=find_peaks(signal_a,prominence=max(.1,.1*full_range),distance=25)
    periods=np.diff(dynamics_t[dynamics_keep][candidate_peaks])
    settled=(full_range>.05 and len(candidate_peaks)>=6 and
             abs(ranges[0]-ranges[1])<.2*max(ranges) and
             len(periods)>0 and np.std(periods)/np.mean(periods)<.1)
    retained_amplitude.append(full_range/2 if settled else np.nan)
    sweep_period.append(float(np.mean(periods)) if settled else np.nan)
    sweep_frequency.append(float(1/np.mean(periods)) if settled else np.nan)
    sweep_status.append("oscillatory" if settled else
                        "rest" if full_range<1e-3 else "unresolved")
retained_amplitude=np.asarray(retained_amplitude)
sweep_period=np.asarray(sweep_period);sweep_frequency=np.asarray(sweep_frequency)
assert sweep_status[0]=="rest" and sweep_status[np.argmin(abs(alpha_dynamics-10))]=="oscillatory"
at_ten=np.argmin(abs(alpha_dynamics-10))
assert 1<retained_amplitude[at_ten]<4 and 3<sweep_period[at_ten]<7
assert abs(sweep_frequency[at_ten]-1/sweep_period[at_ten])<1e-12
fig,axes=plt.subplots(1,3,figsize=(11.2,3.1),sharex=True,layout="constrained")
for axis,values,label,colour in zip(axes,
    (retained_amplitude,sweep_period,sweep_frequency),
    ("amplitude A", "peak period T", "frequency f"),
    (d_purple,d_green,d_orange)):
    axis.plot(alpha_dynamics,values,"o-",ms=3,color=colour)
    axis.axvline(3*np.cbrt(2),color=d_red,ls="--",lw=1)
    axis.set_ylabel(label)
    axis.set_xlabel("alpha (dimensionless)")
render_figure(fig,"p2-repressilator-amplitude-sweep")
print("alpha=10 retained amplitude, period, frequency:",
      retained_amplitude[np.argmin(abs(alpha_dynamics-10))],
      sweep_period[np.argmin(abs(alpha_dynamics-10))],
      sweep_frequency[np.argmin(abs(alpha_dynamics-10))])
print("sweep status counts:",{s:sweep_status.count(s) for s in set(sweep_status)})''', 'slide-figure-p2-rep-amplitude'),
        code('p2-rep-sweep-traces', '''fig,axes=plt.subplots(1,3,figsize=(11.2,3.2),sharey=True,layout="constrained")
for axis,a in zip(axes,(1.,5.,10.)):
    sol=sweep_solutions[a]
    for series,label,colour in zip(sol.y,("p1","p2","p3"),(d_purple,d_green,d_orange)):
        axis.plot(dynamics_t,series,color=colour,label=label,lw=1.2)
    axis.set(xlim=(120,160),xticks=(120,140,160) if a==10 else (120,140),
             title=f"alpha={a:g}",
             xlabel="dimensionless time")
axes[0].set_ylabel("scaled protein")
axes[-1].legend(frameon=False,ncol=3,loc="upper right")
render_figure(fig,"p2-repressilator-alpha-traces")''', 'slide-figure-p2-rep-alpha-traces'),
        md('p2-rep-signal', r'''### Retained signal, peaks, and spectrum

Use the **same** $p_1$ series after discarding $t<60$ for both diagnostics.
The Fourier transform decomposes the retained trace into sinusoidal frequencies;
after subtracting its mean, the zero-frequency offset is removed. The one-sided
power spectrum keeps the nonnegative frequencies and squares each Fourier
magnitude. A dominant frequency $f$ suggests a period $1/f$; independently,
peak-to-peak times estimate that period directly. Finite duration gives bins
separated by about $1/(t_{\\mathrm{end}}-t_{\\mathrm{start}})$, and partial
cycles spread power across bins. Compare the two estimates within this
resolution. This is a numerical diagnostic for the simplified model, not a
spectral measurement reported by Elowitz and Leibler.'''),
        code('p2-rep-signal-code', '''keep=rep_times>=60
retained_t=rep_times[keep]
signal=rep_solutions[10.].y[0,keep]
peaks,props=find_peaks(signal,prominence=.5,distance=80)
peak_periods=np.diff(retained_t[peaks])
f_peak=1/np.mean(peak_periods)
dt=retained_t[1]-retained_t[0]
frequency=np.fft.rfftfreq(len(signal),d=dt)
power=np.abs(np.fft.rfft(signal-np.mean(signal)))**2
f_fft=frequency[np.argmax(power[1:])+1]
resolution=frequency[1]-frequency[0]
print("peaks",len(peaks),"period mean/std",np.mean(peak_periods),np.std(peak_periods))
print("peak frequency",f_peak,"FFT frequency",f_fft,"FFT bin width",resolution)
assert len(peaks)>8 and abs(f_peak-f_fft)<resolution
fig,axes=plt.subplots(1,2,figsize=(10,3.6),layout="constrained")
axes[0].plot(retained_t,signal,color=d_purple)
axes[0].scatter(retained_t[peaks],signal[peaks],color=d_orange,s=16)
axes[0].set(xlim=(60,100),xlabel="dimensionless time",
            ylabel="p1 (dimensionless)",title="retained signal and peaks")
axes[1].plot(frequency[1:],power[1:],color=d_green)
axes[1].axvline(f_peak,color=d_orange,ls="--",label="peak estimate")
axes[1].set(xlim=(0,1),xlabel="frequency (inverse dimensionless time)",
            ylabel="one-sided power (a.u.)",title="same retained p1")
axes[1].legend(frameon=False)
render_figure(fig,"p2-repressilator-signal")''', 'slide-figure-p2-rep-signal'),
        md('p2-bruss-flow-model', r'''## 3. Brusselator transfer — interactions before computation

Treat $X$ and $Y$ as abstract, dimensionless species. The effective model flows
are an input $a$ to $X$, removal of $X$ at rate $x$, transfer $X\to Y$ at rate
$bx$, and autocatalytic transfer $Y\to X$ at rate $x^2y$. These signed flows
give

\[ \begin{aligned}
\dot x&=a-x-bx+x^2y,\\
\dot y&=bx-x^2y,\\
\dot x+\dot y&=a-x.
\end{aligned} \]

The final identity checks that internal transfers cancel. This is a diagram
of the ODE's effective flows, not a claim that the plotted arrows are individual
biochemical reactions.'''),
        code('p2-bruss-flow', '''fig,ax=plt.subplots(figsize=(7.2,2.8),layout="constrained")
ax.set(xlim=(0,1),ylim=(0,1));ax.set_axis_off()
ax.text(.35,.5,"X\\nstate x",ha="center",va="center",
        bbox=dict(boxstyle="round,pad=0.55",fc="#eee8f6",ec=d_purple,lw=1.7))
ax.text(.75,.5,"Y\\nstate y",ha="center",va="center",
        bbox=dict(boxstyle="round,pad=0.55",fc="#e5f3ea",ec=d_green,lw=1.7))
arrow=dict(arrowstyle="->",lw=2,color=d_purple,shrinkA=0,shrinkB=0)
ax.annotate("",xy=(.23,.5),xytext=(.04,.5),arrowprops=arrow)
ax.text(.11,.62,"input a",ha="center",fontsize=11)
ax.annotate("",xy=(.67,.68),xytext=(.43,.68),arrowprops=arrow)
ax.text(.55,.78,r"$bx$",ha="center",fontsize=11)
ax.annotate("",xy=(.43,.32),xytext=(.67,.32),
            arrowprops={**arrow,"color":d_orange})
ax.text(.55,.20,r"$x^2y$",ha="center",fontsize=11)
ax.annotate("",xy=(.35,.07),xytext=(.35,.34),arrowprops=arrow)
ax.text(.48,.08,"loss x",ha="left",fontsize=11)
render_figure(fig,"p2-brusselator-interactions")
flow_rate=brusselator(0,[1.2,2.],dict(a=1.,b=1.5))
assert np.isclose(sum(flow_rate),1.-1.2)''', 'slide-figure-p2-bruss-flow'),
        md('p2-transfer-task', r'''### Student task before the debrief

Before reading the next cells, implement the vector field, evaluate it at one state, simulate matched $b=1.5$ and $b=2.5$ cases, draw phase portraits with both nullclines, check the equilibrium and Jacobian, and sweep $b$. Use $a=1$, $[x(0),y(0)]=[1.2,2.0]$, LSODA, $t\in[0,80]$, and retain $t\ge30$. **Prediction:** Does the equilibrium disappear at $b=2$?

The completed instructor answer follows.'''),
        md('p2-bruss-model', r'''### Instructor debrief: model and one rate

\[ \begin{aligned}
\dot x&=a-(b+1)x+x^2y,\\
\dot y&=bx-x^2y.
\end{aligned} \]

The model is dimensionless. The analytic equilibrium is $x^*=a$, $y^*=b/a$. For $a=1$, this is $(1,b)$.''', 'instructor-only'),
        code('p2-bruss-one-state', '''bruss_state=np.array([1.2,2.0])
print("b=1.5 rate at initial state",brusselator(0,bruss_state,dict(a=1.,b=1.5)))''', 'instructor-only'),
        code('p2-bruss-matched', '''bruss_t=np.linspace(0,80,1601);bruss_initial=[1.2,2.0]
bruss_solutions={b:simulate(brusselator,bruss_initial,(0,80),dict(a=1.,b=b),
                            t_eval=bruss_t,method="LSODA") for b in [1.5,2.5]}
fig,axes=plt.subplots(2,2,figsize=(9.5,5.3),sharex="row",sharey="row",layout="constrained")
for col,(b,sol) in enumerate(bruss_solutions.items()):
    axes[0,col].plot(bruss_t,sol.y[0],color=d_purple,label="x")
    axes[0,col].plot(bruss_t,sol.y[1],color=d_green,label="y")
    axes[0,col].axvspan(0,30,color="0.9")
    axes[0,col].set_title(f"b={b}")
    axes[1,col].plot(bruss_t[bruss_t>=30],sol.y[0,bruss_t>=30],color=d_purple)
    axes[1,col].plot(bruss_t[bruss_t>=30],sol.y[1,bruss_t>=30],color=d_green)
axes[0,0].set_ylabel("states, full (dimensionless)")
axes[1,0].set_ylabel("states, retained (dimensionless)")
axes[0,1].legend(frameon=False,ncol=2)
for ax in axes[1]:ax.set_xlabel("dimensionless time")
render_figure(fig,"p2-brusselator-timeseries")''', 'slide-figure-p2-bruss-timeseries'),
        md('p2-bruss-nullclines', r'''At $a=1$ and $x>0$, the nullclines are

\[ \begin{aligned}
\dot x=0&\iff y=\frac{(b+1)x-1}{x^2},\\
\dot y=0&\iff y=\frac{b}{x}.
\end{aligned} \]

Their intersection is $(1,b)$. Numerical contours of the derivative components cross at the same point. The axes, initial state, solver, and duration are matched between panels.'''),
        code('p2-bruss-phase', '''fig,axes=plt.subplots(1,2,figsize=(9.5,4),sharex=True,sharey=True,layout="constrained")
xx=np.linspace(.35,2.1,200)
for ax,(b,sol) in zip(axes,bruss_solutions.items()):
    X,Y=np.meshgrid(np.linspace(.35,2.1,31),np.linspace(.2,4.2,31))
    DX=1-(b+1)*X+X*X*Y;DY=b*X-X*X*Y
    speed=np.hypot(DX,DY)
    ax.quiver(X,Y,DX/np.maximum(speed,1e-12),DY/np.maximum(speed,1e-12),
              color=d_purple,alpha=.25)
    ax.plot(xx,((b+1)*xx-1)/xx**2,color=d_orange,label="analytic dx/dt=0")
    ax.plot(xx,b/xx,color=d_green,label="analytic dy/dt=0")
    ax.contour(X,Y,DX,[0],colors=[d_orange],linestyles=":")
    ax.contour(X,Y,DY,[0],colors=[d_green],linestyles=":")
    ax.plot(*sol.y,color=d_purple,lw=1.3,label="trajectory")
    ax.scatter(1,b,color=d_red if b>2 else d_green,s=70,zorder=5)
    ax.set(xlim=(.35,2.1),ylim=(.2,4.2),xlabel="x (dimensionless)",title=f"b={b}")
axes[0].set_ylabel("y (dimensionless)");axes[1].legend(fontsize=7,frameon=False)
render_figure(fig,"p2-brusselator-phase")''', 'slide-figure-p2-bruss-phase'),
        md('p2-bruss-stability', r'''### Equilibrium, Jacobian, and sweep

At $(a,b/a)$, the Jacobian is

\[ \begin{aligned}
J^*&=\begin{bmatrix}b-1&a^2\\-b&-a^2\end{bmatrix},\\
\operatorname{tr}J^*&=b-1-a^2,\qquad\det J^*=a^2.
\end{aligned} \]

For $a=1$, the trace changes sign at $b=2$, while the determinant remains positive. This locates the **local stability boundary**. The retained trajectory separately establishes oscillation for the sampled $b=2.5$ protocol; an eigenvalue crossing alone is not a complete bifurcation proof.'''),
        code('p2-bruss-sweep', '''b_grid=np.linspace(.5,3.5,241)
max_real=[];residuals=[]
for b in b_grid:
    pars=dict(a=1.,b=float(b)); eq=np.array([1.,b])
    residuals.append(np.linalg.norm(brusselator(0,eq,pars),np.inf))
    analytic=np.array([[b-1,1],[-b,-1.]])
    assert np.max(np.abs(numerical_jacobian(brusselator,eq,pars)-analytic))<1e-6
    max_real.append(np.max(np.linalg.eigvals(analytic).real))
fig,axes=plt.subplots(2,1,figsize=(6.5,5),sharex=True,layout="constrained")
axes[0].plot(b_grid,b_grid,color=d_purple)
axes[0].set_ylabel("equilibrium y*=b (dimensionless)")
axes[1].plot(b_grid,max_real,color=d_orange)
axes[1].axhline(0,color="black",ls=":")
axes[1].set(xlabel="b (dimensionless)",ylabel="max Re(eigenvalue)")
for ax in axes:ax.axvline(2,color=d_red,ls="--")
render_figure(fig,"p2-brusselator-sweep")
print("maximum equilibrium residual",max(residuals))
for b in [1.5,2.,2.5]:
    print("b",b,"eigenvalues",np.linalg.eigvals([[b-1,1],[-b,-1]]))
retained_ranges={b:float(np.ptp(sol.y[0,bruss_t>=30])) for b,sol in bruss_solutions.items()}
assert retained_ranges[1.5]<.01 and retained_ranges[2.5]>1.
print("retained x ranges",retained_ranges)''', 'slide-figure-p2-bruss-sweep'),
        md('p2-optional', '''## Advanced / optional — beyond the core practical

These extensions can be skipped. They distinguish an idealised production-shutoff
protocol from the lecture's inducer protocol, a sampled cooperativity effect
from an analytic boundary, and a candidate Hopf threshold from a corrected
periodic orbit.''', 'advanced-optional'),
        code('p2-optional-hysteresis', '''# Suppress v production briefly, then return to the same baseline.
from scipy.integrate import solve_ivp
def pulse_run(initial,duration):
    first=simulate(toggle_switch,initial,(0,duration),{**toggle_pars,"alpha_2":0.})
    second=simulate(toggle_switch,first.y[:,-1],(0,30),toggle_pars)
    return first.y[:,-1],second.y[:,-1]
for duration in [1.,2.]:
    end_pulse,end_return=pulse_run([0.,5.],duration)
    print("pulse duration",duration,"pulse end",end_pulse,"return",end_return)
assert pulse_run([0.,5.],1.)[1][1]>4
assert pulse_run([0.,5.],2.)[1][0]>4
# Quasistatic up/down sweeps: after each parameter step, initialise at the prior endpoint.
sweep_up=np.linspace(1,8,71); sweep_down=sweep_up[::-1]
def quasistatic(sequence,initial):
    state=np.array(initial,float); result=[]
    for a in sequence:
        sol=simulate(toggle_switch,state,(0,30),{**toggle_pars,"alpha_1":float(a)})
        state=sol.y[:,-1];result.append(state.copy())
    return np.array(result)
up=quasistatic(sweep_up,[.02,4.9]); down=quasistatic(sweep_down,[7.9,.02])
fig,ax=plt.subplots(figsize=(6,3.7),layout="constrained")
ax.plot(sweep_up,up[:,0],color=d_purple,label="up protocol")
ax.plot(sweep_down,down[:,0],color=d_orange,label="down protocol")
ax.set(xlabel="alpha1 (dimensionless)",ylabel="endpoint u (dimensionless)",
       title="Finite-time switching protocol")
ax.legend(frameon=False)
render_figure(fig,"p2-optional-hysteresis")''', 'advanced-optional','slide-figure-p2-hysteresis'),
        code('p2-optional-cooperativity', '''# Compare like-for-like stable-count maps on the same parameter grid.
coop_axis=np.linspace(.5,8,31)
fig,axes=plt.subplots(1,2,figsize=(8.8,3.7),layout="constrained")
for ax,hill in zip(axes,[2.,4.]):
    stable_map=np.zeros((len(coop_axis),len(coop_axis)),int)
    for iy,a2 in enumerate(coop_axis):
        for ix,a1 in enumerate(coop_axis):
            pars=dict(alpha_1=a1,alpha_2=a2,beta=hill,gamma=hill)
            stable_map[iy,ix]=sum(np.max(np.linalg.eigvals(toggle_jac(r,pars)).real)<-1e-7
                for r in scalar_toggle_roots(a1,a2,hill,hill))
    ax.imshow(stable_map==2,origin="lower",extent=[.5,8,.5,8],interpolation="nearest",
              cmap=ListedColormap(["#eee8f6",d_purple]),vmin=0,vmax=1)
    ax.set(xlabel="alpha1 (dimensionless)",ylabel="alpha2 (dimensionless)",
           title=f"beta=gamma={hill}; two stable: {np.sum(stable_map==2)} cells")
render_figure(fig,"p2-optional-cooperativity")''', 'advanced-optional','slide-figure-p2-coop'),
        md('p2-optional-hopf', r'''### Candidate Hopf threshold and shooting

With $n=3$ and $b_0=0$, define

\[ \begin{aligned}
k&=\frac{3(p^*)^3}{1+(p^*)^3},\\
\lambda_{\mathrm{pair}}&=-1+\frac{k}{2}\ \pm i\frac{\sqrt 3\,k}{2},\\
\operatorname{Re}\lambda_{\mathrm{pair}}=0
&\iff k=2\iff(p^*)^3=2,\\
\alpha_{\mathrm{candidate}}&=3\sqrt[3]{2}\approx3.78.
\end{aligned} \]

The third eigenvalue is $-1-k<0$. This is a **candidate Hopf threshold from
local linearization**; it does not establish orbit criticality or global branch
structure. This is the complex-pair crossing test discussed in Lecture 2.

Seed shooting from two consecutive peaks of the retained $p_1$ signal at $\alpha=10$. The shooting routine corrects closure with a phase condition and computes Floquet multipliers. A failed correction is represented by a gap.''', 'advanced-optional'),
        code('p2-optional-orbit', '''candidate_alpha=3*np.cbrt(2.)
print("candidate Hopf alpha",candidate_alpha)
seed_t=retained_t[peaks[0]:peaks[1]+1]
seed_orbit=rep_solutions[10.].y[:,keep][:,peaks[0]:peaks[1]+1]
seed_t=seed_t-seed_t[0]
orbit_branch=continue_periodic_orbit(repressilator,seed_orbit,seed_t,"alpha",
                                    rep_base,parameter_values=[10.,10.5])
print("converged",orbit_branch.converged,"periods",orbit_branch.periods)
print("Floquet multipliers",orbit_branch.floquet_multipliers)
assert np.all(orbit_branch.converged)
for multipliers in orbit_branch.floquet_multipliers:
    neutral=np.argmin(abs(multipliers-1))
    assert abs(multipliers[neutral]-1)<1e-3
    assert np.max(np.delete(abs(multipliers),neutral))<1
# Independently reproduce the first shooting correction and its closure residual.
seed_state=seed_orbit[:,0].copy()
tangent=seed_orbit[:,1]-seed_orbit[:,0]
tangent=tangent/np.linalg.norm(tangent)
def closure(candidate):
    state=candidate[:3]; period=np.exp(candidate[3])
    solution=solve_ivp(lambda t,y:repressilator(t,y,rep_base),(0,period),state,
                       rtol=1e-8,atol=1e-10,method="LSODA")
    return np.r_[solution.y[:,-1]-state,np.dot(state-seed_state,tangent)]
correction=root(closure,np.r_[seed_state,np.log(seed_t[-1])])
closure_residual=np.linalg.norm(closure(correction.x)[:3],np.inf)
assert correction.success and closure_residual<1e-6
assert abs(np.exp(correction.x[3])-orbit_branch.periods[0])<1e-3
print("shooting closure residual",closure_residual)
fig,axes=plt.subplots(1,2,figsize=(8.6,3.4),layout="constrained")
valid=orbit_branch.converged
axes[0].plot(np.where(valid,orbit_branch.parameters,np.nan),
             np.where(valid,orbit_branch.periods,np.nan),"o-",color=d_purple)
axes[0].set(xlabel="alpha (dimensionless)",ylabel="period (dimensionless)")
for i,a in enumerate(orbit_branch.parameters):
    if valid[i]:
        mult=orbit_branch.floquet_multipliers[i]
        nontrivial=np.delete(abs(mult),np.argmin(abs(mult-1)))
        axes[1].scatter([a]*len(nontrivial),nontrivial,color=d_green)
axes[1].axhline(1,color=d_red,ls="--")
axes[1].set(xlabel="alpha (dimensionless)",ylabel="nontrivial |Floquet multiplier|")
render_figure(fig,"p2-optional-periodic-orbit")''', 'advanced-optional','slide-figure-p2-orbit'),
        md('p2-conclusion', '''## P2.10 Coursework connection

[DISCUSS FIGURE] The toggle has two attracting expression states separated by a saddle at the worked parameter pair. In the simplified repression ring, weak production rests while the high-production example oscillates; peak timing and the one-sided spectrum agree on the retained signal. For the Brusselator, $(1,b)$ exists on both sides of $b=2$, while its local stability changes and the matched $b=2.5$ retained trajectory oscillates. These are matched model diagnostics, not causal comparisons between different biological circuits.

P1 and P2 supply the core computational toolkit for Coursework 2. Functions provided as part of SEMTM0009 may be reused. Students remain responsible for implementing their assigned model, choosing parameters and analyses, producing figures, and interpreting results. [COMMON ERROR] copying an example's parameter range into an unrelated paper model.''', 'instructor-only'),
    ]
    by_id = {cell['id']: cell for cell in cells}
    by_id['p2-lecture-toggle-bridge']['source'] = by_id['p2-lecture-toggle-bridge']['source'].replace(
        '### From Lecture 4 to the practical toggle',
        '## P2.1 From neurons to genetic networks\n\nThe same `model(t, state, params)` interface applies to a genetic circuit. Different biology calls for a new model, while simulation and stability methods transfer.\n\n### From Lecture 4 to the practical toggle')
    by_id['p2-toggle-model']['source'] = by_id['p2-toggle-model']['source'].replace(
        '## 1. Toggle: from circuit to one local rate', '## P2.2 Toggle-switch model')
    by_id['p2-toggle-dynamics']['source'] = by_id['p2-toggle-dynamics']['source'].replace(
        '### Matched simulation and phase portrait', '## P2.3 Toggle phase portrait and bistability')
    by_id['p2-rep-circuit']['source'] = by_id['p2-rep-circuit']['source'].replace(
        '## 2. From toggle to repressilator: change the wiring', '## P2.4 From two nodes to three')
    by_id['p2-rep-signal']['source'] = by_id['p2-rep-signal']['source'].replace(
        '### Retained signal, peaks, and spectrum', '## P2.6 Oscillation analysis\n\n### Retained signal, peaks, and spectrum')
    by_id['p2-rep-stability']['source'] = by_id['p2-rep-stability']['source'].replace(
        '### Equilibrium and stability sweep', '## P2.8 Hopf bifurcation and continuation\n\n### Equilibrium and stability sweep')
    by_id['p2-bruss-flow-model']['source'] = by_id['p2-bruss-flow-model']['source'].replace(
        '## 3. Brusselator transfer — interactions before computation',
        '## P2.9 Brusselator transfer\n\n### Interactions before computation')
    new_cells = {
        'p2-rep-simulation-heading': md('p2-rep-simulation-heading', '''## P2.5 Repressilator simulation

[STOP — ASK FOR PREDICTION] At fixed initial state and solver, which value of production rate should rest and which should oscillate? [COMMON ERROR] reading a transient peak as a sustained cycle. The original Elowitz–Leibler circuit contains mRNA and protein states; this three-protein model is a dimensionless teaching reduction.'''),
        'p2-rep-space-heading': md('p2-rep-space-heading', '''## P2.7 Higher-dimensional state space

[DISCUSS FIGURE] Compare the full three-state retained trajectory with its two-state projection. A projection can conceal separation in the third coordinate; two nullcline curves are insufficient for the full system.'''),
        'p2-rep-hopf-core': md('p2-rep-hopf-core', r'''### Local transition and sampled periodic envelope

The symmetric equilibrium loses local stability when a complex eigenvalue pair crosses the imaginary axis. For this reduced model with Hill exponent three and zero basal production, the candidate occurs at $\alpha=3\sqrt[3]{2}\approx3.78$. This is a local candidate; a corrected periodic orbit provides separate evidence. The sampled orbit envelope below uses $\alpha=10$ and $10.5$, away from onset, and makes no claim that these two points trace the branch all the way to the candidate threshold. [COMMON ERROR] calling the crossing alone a fully characterized Hopf bifurcation.'''),
        'p2-rep-orbit-envelope': code('p2-rep-orbit-envelope', '''seed_t=retained_t[peaks[0]:peaks[1]+1]
seed_orbit=rep_solutions[10.].y[:,keep][:,peaks[0]:peaks[1]+1]
seed_t=seed_t-seed_t[0]
orbit_branch=continue_periodic_orbit(repressilator,seed_orbit,seed_t,"alpha",
    rep_base,parameter_values=[10.,10.5])
valid=orbit_branch.converged
assert np.all(valid)
fig,ax=plt.subplots(figsize=(6.4,3.8),layout="constrained")
for values,label,colour in ((orbit_branch.minima[:,0],"p1 minimum",d_green),
                            (orbit_branch.maxima[:,0],"p1 maximum",d_purple)):
    for stable,style in ((True,"-"),(False,"--")):
        mask=valid & (orbit_branch.stable==stable)
        ax.plot(np.where(mask,orbit_branch.parameters,np.nan),
                np.where(mask,values,np.nan),"o"+style,color=colour,label=label if stable else None)
ax.set(xlabel="alpha (dimensionless)",ylabel="p1 envelope (dimensionless)",
       title="Corrected sampled orbit; gaps indicate failed corrections")
ax.legend(frameon=False)
render_figure(fig,"p2-repressilator-orbit-envelope")''', 'slide-figure-p2-rep-envelope'),
    }
    rep_ids = ['p2-rep-circuit', 'p2-rep-simulation-heading', 'p2-rep-one-state',
               'p2-rep-timeseries', 'p2-rep-signal', 'p2-rep-amplitude-sweep',
               'p2-rep-sweep-traces', 'p2-rep-signal-code', 'p2-rep-space-heading',
               'p2-rep-space', 'p2-rep-stability', 'p2-rep-sweep',
               'p2-rep-hopf-core', 'p2-rep-orbit-envelope']
    start = next(i for i, cell in enumerate(cells) if cell['id'] == 'p2-rep-circuit')
    stop = next(i for i, cell in enumerate(cells) if cell['id'] == 'p2-bruss-flow-model')
    cells[start:stop] = [by_id.get(identifier, new_cells.get(identifier)) for identifier in rep_ids]
    assert all(cell is not None for cell in cells)
    notebook=nbformat.v4.new_notebook(cells=cells)
    notebook['metadata']={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
        'language_info':{'name':'python','version':'3.12'},
        'semtm0009':{'audience':'instructor','practical':'P2','canonical':True}}
    return notebook

if __name__=='__main__':
    OUTPUT.parent.mkdir(parents=True,exist_ok=True)
    nbformat.write(build_notebook(),OUTPUT)
    print(OUTPUT)
