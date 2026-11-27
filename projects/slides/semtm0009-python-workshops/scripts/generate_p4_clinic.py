"""Generate P4 notebooks and exact code listings. LaTeX is authored separately."""
from pathlib import Path
import nbformat as nb

ROOT = Path(__file__).resolve().parents[1]
SLUG = 'p4-coursework-skills-clinic'
PACKAGE_REF = '4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee'
SECTIONS = [
    ('Metabolic example: connect feedback to flows', 10),
    ('Biological flows → equations → code', 15),
    ('Compare matched temporal dynamics', 15),
    ('Construct the geometry progressively', 20),
    ('Explain recovery and instability', 15),
    ('Connect parameter changes to branches', 20),
    ('Worked basal-conversion comparison', 15),
    ('Build a biological argument', 10),
]
BOOTSTRAP = '''import subprocess, sys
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
    print("Local execution: installation skipped")'''
IMPORTS = '''from pathlib import Path
import sys, platform
import numpy as np
import scipy
import matplotlib
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import root, brentq
from scipy.signal import find_peaks
try:
    import semtm0009
except ModuleNotFoundError:
    # Optional source-checkout fallback; isolated execution supplies PYTHONPATH.
    if not (Path.cwd() / "python/semtm0009").is_dir():
        raise ModuleNotFoundError("Supply the reviewed semtm0009 package; local setup never installs it.")
    sys.path.insert(0, str(Path.cwd() / "python"))
    import semtm0009
from semtm0009 import (continue_equilibrium, continue_periodic_orbit,
    numerical_jacobian, configure_figure_output,
    d_purple, d_green, d_orange, d_red)
FIGURE_OUTPUT_MODE = "inline"
FIGURE_DIRECTORY = Path.cwd() / "figures/generated"
render_figure = configure_figure_output(FIGURE_OUTPUT_MODE, FIGURE_DIRECTORY)
plt.rcParams.update({"font.size": 11, "axes.spines.top": False,
    "axes.spines.right": False, "axes.prop_cycle": plt.cycler(
        color=[d_purple, d_green, d_orange, d_red])})
print({"Python": platform.python_version(), "NumPy": np.__version__,
       "SciPy": scipy.__version__, "Matplotlib": matplotlib.__version__,
       "package": semtm0009.__file__, "reviewed_ref": PACKAGE_GIT_REF})'''
FLOW = r'''fig,ax = plt.subplots(figsize=(7,1.85))
ax.set(xlim=(0,10),ylim=(0,2.5)); ax.axis("off")
for x,label,color in [(3,"y\nsubstrate",d_green),(7,"x\nproduct / activator",d_purple)]:
    ax.text(x,1.2,label,ha="center",va="center",fontsize=13,
        bbox=dict(boxstyle="round,pad=.5",fc="white",ec=color,lw=2))
ax.annotate("",(2.1,1.2),(.2,1.2),arrowprops=dict(arrowstyle="->",lw=2,color=d_green))
ax.text(.8,2.05,"supply b",ha="center")
for height,label,rad in [(2.05,"basal conversion ay",-.25),(.2,r"feedback conversion $x^2y$",.25)]:
    ax.annotate("",(5.5,1.2),(4.0,1.2),arrowprops=dict(arrowstyle="->",lw=2,
        color=d_orange,connectionstyle=f"arc3,rad={rad}"))
    ax.text(5,height,label,ha="center",fontsize=11)
ax.annotate("",(9.8,1.2),(8.5,1.2),arrowprops=dict(arrowstyle="->",lw=2,color=d_purple))
ax.text(9,2.05,"removal x",ha="center")
fig.tight_layout(); render_figure(fig,"p4-flows")'''
MODEL = '''def selkov(t, state, params):
    x, y = state
    conversion = (params["a"] + x*x)*y
    return np.array([-x + conversion, params["b"] - conversion])'''
RATE = '''p = {"a": 0.1, "b": 0.6}
state = np.array([0.5, 1.0])
rate = selkov(0., state, p)
print("state", state, "rate", rate)
assert np.allclose(rate, [-0.15, 0.25])'''
SIMULATE = '''def integrate(b, a=0.1, initial=(0.5, 1.0), end=600.,
              rtol=1e-8, atol=1e-10):
    params = {"a": a, "b": b}
    times = np.linspace(0., end, round(end/0.05) + 1)
    sol = solve_ivp(lambda t,z: selkov(t,z,params), (0.,end), initial,
        t_eval=times, method="LSODA", rtol=rtol, atol=atol)
    if not sol.success or not np.all(np.isfinite(sol.y)):
        raise RuntimeError(sol.message)
    return sol
b_values = [0.3, 0.6, 0.9]
solutions = {b: integrate(b) for b in b_values}'''
EARLY = '''fig, axes = plt.subplots(1,3,figsize=(11.4,3.3),sharex=True,sharey=True)
for ax,b in zip(axes,b_values):
    sol = solutions[b]
    ax.plot(sol.t,sol.y[0],color=d_purple,label="x: product pool")
    ax.plot(sol.t,sol.y[1],color=d_green,ls="--",label="y: substrate pool")
    ax.set(xlim=(0,60),ylim=(0,2.7),xlabel="Dimensionless time",title=f"b={b:.1f}")
axes[0].set_ylabel("Dimensionless pool size")
axes[-1].legend(fontsize=8)
fig.tight_layout()
render_figure(fig,"p4-early")'''
RETAINED = EARLY.replace('(0,60)', '(300,360)').replace('"p4-early"', '"p4-retained"')
METRICS = '''# Analysis uses ALL retained samples, not just the displayed 300–360 window.
for b,sol in solutions.items():
    keep = sol.t >= 300
    amplitude = np.ptp(sol.y[:,keep],axis=1)  # full range, not half-range
    peaks,_ = find_peaks(sol.y[0,keep],prominence=0.05)
    period = np.mean(np.diff(sol.t[keep][peaks])) if len(peaks)>3 else np.nan
    print(f"b={b}: ranges x,y={amplitude}; x peaks={len(peaks)}; T={period:.4f}")'''
GRID = '''# Expose each layer before using a reusable portrait helper.
xx,yy = np.meshgrid(np.linspace(0.05,2.1,17),np.linspace(0.05,2.7,18))
dx,dy = selkov(0.,[xx,yy],p)
speed = np.maximum(np.hypot(dx,dy),1e-12)
fig,ax = plt.subplots(figsize=(6,4))
ax.scatter(xx,yy,s=5,color="0.5")
ax.set(xlim=(0,2.1),ylim=(0,2.7),xlabel="x: product pool",ylabel="y: substrate pool")
fig.tight_layout(); render_figure(fig,"p4-sampled")
fig,ax = plt.subplots(figsize=(6,4))
ax.quiver(xx,yy,dx/speed,dy/speed,color="0.55",alpha=.7)
ax.set(xlim=(0,2.1),ylim=(0,2.7),xlabel="x: product pool",ylabel="y: substrate pool")
fig.tight_layout(); render_figure(fig,"p4-arrows")'''
NULLCLINES = '''x_grid = np.linspace(0.,2.1,500)
y_dx_zero = x_grid/(p["a"]+x_grid**2)
y_dy_zero = p["b"]/(p["a"]+x_grid**2)
# Check the corresponding component, not the entire velocity.
assert np.max(np.abs(selkov(0.,[x_grid,y_dx_zero],p)[0])) < 1e-12
assert np.max(np.abs(selkov(0.,[x_grid,y_dy_zero],p)[1])) < 1e-12
fig,ax = plt.subplots(figsize=(6,4))
ax.quiver(xx,yy,dx/speed,dy/speed,color="0.7",alpha=.5)
ax.plot(x_grid,y_dx_zero,color=d_purple,label="dx/dt=0")
ax.plot(x_grid,y_dy_zero,color=d_green,ls="--",label="dy/dt=0")
ax.set(xlim=(0,2.1),ylim=(0,2.7),xlabel="x: product pool",ylabel="y: substrate pool")
ax.legend(); fig.tight_layout(); render_figure(fig,"p4-nullclines")'''
EQUILIBRIUM = '''def equilibrium(b, a=0.1):
    return np.array([b,b/(a+b*b)])
root_result = root(lambda z: selkov(0.,z,p), [0.7,1.2])
eq = equilibrium(p["b"],p["a"])
residual = np.linalg.norm(selkov(0.,root_result.x,p),np.inf)
assert root_result.success and residual < 1e-9
assert np.allclose(root_result.x,eq,atol=1e-8)
print("Analytical / numerical:",eq,root_result.x,"residual:",residual)'''
PORTRAITS = '''def draw_portrait(ax,b,a=0.1,layer=5):
    params = {"a":a,"b":b}
    u,v = selkov(0.,[xx,yy],params)
    norm = np.maximum(np.hypot(u,v),1e-12)
    ax.quiver(xx,yy,u/norm,v/norm,color="0.75",alpha=.55)
    ax.plot(x_grid,x_grid/(a+x_grid**2),color=d_purple,label="dx/dt=0")
    ax.plot(x_grid,b/(a+x_grid**2),color=d_green,ls="--",label="dy/dt=0")
    z = equilibrium(b,a)
    if layer >= 4:
        ax.plot(*z,"o",ms=8,mec="black",mfc="white",label="validated equilibrium")
    if layer >= 5:
        for initial,style in [((.5,1.),"-"),((.2,2.),":"),((1.2,.5),"-.")]:
            sol = integrate(b,a,initial)
            ax.plot(*sol.y,color="0.2",lw=.8,ls=style)
        ax.plot(*integrate(b,a).y[:,6000:],color=d_orange,lw=1.6,label="retained path")
    ax.set(xlim=(0,2.1),ylim=(0,2.7),xlabel="x: product pool",title=f"a={a:g}, b={b:g}")
    ax.set_ylabel("y: substrate pool")
for layer,name in [(4,"p4-root"),(5,"p4-trajectories")]:
    fig,ax = plt.subplots(figsize=(6,4))
    draw_portrait(ax,0.6,layer=layer)
    ax.legend(fontsize=8); fig.tight_layout(); render_figure(fig,name)
fig,axes = plt.subplots(1,3,figsize=(11.4,3.5),sharex=True,sharey=True)
for ax,b in zip(axes,b_values):
    draw_portrait(ax,b)
axes[-1].legend(fontsize=7)
fig.tight_layout(); render_figure(fig,"p4-portraits")'''
JACOBIAN = '''def jacobian(state,params):
    x,y = state
    q = params["a"]+x*x
    return np.array([[-1+2*x*y,q],[-2*x*y,-q]])
for b in b_values:
    params = {"a":0.1,"b":b}
    z = equilibrium(b)
    J = jacobian(z,params)
    J_numeric = numerical_jacobian(selkov,z,params)
    assert np.allclose(J,J_numeric,atol=1e-7)
    print(f"b={b}: eigenvalues={np.linalg.eigvals(J)}")'''
STABILITY = '''b_grid = np.linspace(.2,1.,401)
leading = np.array([np.max(np.linalg.eigvals(
    jacobian(equilibrium(b),{"a":.1,"b":b})).real) for b in b_grid])
trace = lambda b: np.trace(jacobian(equilibrium(b),{"a":.1,"b":b}))
crossings = [brentq(trace,.3,.6),brentq(trace,.6,.9)]
fig,ax = plt.subplots(figsize=(7,3.5))
ax.plot(b_grid,leading,color=d_purple,label="largest real eigenvalue part")
ax.axhline(0,color="0.4",ls=":")
for b in crossings:
    ax.axvline(b,color=d_orange,ls="--",label=f"crossing b={b:.4f}")
ax.set(xlabel="Substrate supply b",ylabel="Local growth / decay rate")
ax.legend(fontsize=9); fig.tight_layout(); render_figure(fig,"p4-stability")
print("Local stability crossings:",crossings)'''
PERTURBATIONS = '''fig,axes = plt.subplots(1,3,figsize=(11.4,3.3),sharex=True,sharey=True)
for ax,b in zip(axes,b_values):
    z = equilibrium(b)
    sol = integrate(b,initial=z+[1e-3,0])
    distance = np.linalg.norm(sol.y-z[:,None],axis=0)
    ax.semilogy(sol.t,np.maximum(distance,1e-12),color=d_purple)
    ax.set(xlim=(0,150),ylim=(1e-11,3),xlabel="Dimensionless time",title=f"b={b}")
axes[0].set_ylabel("Distance from equilibrium")
fig.tight_layout(); render_figure(fig,"p4-perturbations")'''
BRANCH = '''branch = continue_equilibrium(selkov,equilibrium(.2),"b",{"a":.1,"b":.2},
    initial_parameter_step=.005,arclength_step=.01,max_points=400,
    parameter_bounds=(.2,1.))
branch_residuals = np.array([np.linalg.norm(selkov(0.,z,{"a":.1,"b":b}),np.inf)
    for b,z in zip(branch.parameters,branch.states)])
valid = branch.converged & (branch_residuals < 1e-8)
assert np.count_nonzero(valid) > 50
assert np.allclose(branch.states[valid,0],branch.parameters[valid],atol=1e-7)
fig,axes = plt.subplots(2,1,figsize=(7,4.8),sharex=True,
    gridspec_kw={"height_ratios":[3,1]})
for stable,style in [(True,"-"),(False,"--")]:
    mask = valid & (branch.stable==stable)
    axes[0].plot(branch.parameters,np.where(mask,branch.states[:,1],np.nan),
        style,color=d_purple,label=("stable" if stable else "unstable")+" equilibrium")
axes[1].semilogy(branch.parameters,np.maximum(branch_residuals,1e-16),color=d_green)
axes[0].set(ylabel="Equilibrium substrate y*"); axes[0].legend(fontsize=9)
axes[1].set(xlabel="Substrate supply b",ylabel="Residual")
fig.tight_layout(); render_figure(fig,"p4-equilibrium-branch")'''
PEAKS = '''cycle_sol = solutions[.6]
keep = cycle_sol.t >= 300
peak_indices,_ = find_peaks(cycle_sol.y[0,keep],prominence=.05)
peak_times = cycle_sol.t[keep][peak_indices]
periods = np.diff(peak_times)
assert len(periods)>3
print("Retained x peak period: mean / SD",periods.mean(),periods.std())
fig,ax = plt.subplots(figsize=(7,3.5))
ax.plot(cycle_sol.t,cycle_sol.y[0],color=d_purple,label="x")
ax.plot(peak_times,cycle_sol.y[0,keep][peak_indices],"o",color=d_orange,label="retained maxima")
ax.set(xlim=(300,340),xlabel="Dimensionless time",ylabel="Product pool x")
ax.legend(); fig.tight_layout(); render_figure(fig,"p4-peaks")'''
PERIODIC = '''# Interpolated maxima give a full-cycle seed, rather than rounded output times.
p_cycle = {"a":.1,"b":.6}
def product_maximum(t,z):
    return selkov(t,z,p_cycle)[0]
product_maximum.direction = -1
seed = solve_ivp(lambda t,z: selkov(t,z,p_cycle),(0,600),[.5,1.],
    events=product_maximum,dense_output=True,method="LSODA",rtol=1e-9,atol=1e-11)
assert seed.success and len(seed.t_events[0])>5
t0,t1 = seed.t_events[0][-2:]
cycle_time = np.linspace(t0,t1,300)
# Walk outward from a robust seed; failure flags must remain visible.
cycle_left = continue_periodic_orbit(selkov,seed.sol(cycle_time),cycle_time,
    "b",p_cycle,parameter_values=[.6,.55,.5])
cycle_right = continue_periodic_orbit(selkov,seed.sol(cycle_time),cycle_time,
    "b",p_cycle,parameter_values=[.6,.65,.7])
cycle_b = np.r_[cycle_left.parameters[::-1],cycle_right.parameters[1:]]
cycle_min = np.vstack([cycle_left.minima[::-1],cycle_right.minima[1:]])
cycle_max = np.vstack([cycle_left.maxima[::-1],cycle_right.maxima[1:]])
cycle_T = np.r_[cycle_left.periods[::-1],cycle_right.periods[1:]]
cycle_ok = np.r_[cycle_left.converged[::-1],cycle_right.converged[1:]]
cycle_stable = np.r_[cycle_left.stable[::-1],cycle_right.stable[1:]]
cycle_floquet = np.vstack([cycle_left.floquet_multipliers[::-1],
                           cycle_right.floquet_multipliers[1:]])
print("b, corrected period, converged, stable")
print(np.column_stack([cycle_b,cycle_T,cycle_ok,cycle_stable]))'''
PERIODIC_CHECKS = '''assert np.all(cycle_ok) and np.all(cycle_stable)
for b,lo,hi,T,mu in zip(cycle_b,cycle_min,cycle_max,cycle_T,cycle_floquet):
    neutral = np.argmin(np.abs(mu-1.))
    transverse = np.abs(np.delete(mu,neutral)[0])
    assert np.all(hi-lo>0.1) and transverse<1.
    print(f"b={b:.2f}: ranges={hi-lo}, T={T:.5f}, transverse multiplier={transverse:.5f}")
# Independently re-integrate the late seed with the corrected b=0.6 period.
seed_state = seed.sol(t0)
corrected_T = cycle_T[np.argmin(abs(cycle_b-.6))]
returned = solve_ivp(lambda t,z: selkov(t,z,p_cycle),(0,corrected_T),seed_state,
    method="DOP853",rtol=1e-11,atol=1e-13)
assert returned.success
seed_closure = np.linalg.norm(returned.y[:,-1]-seed_state,np.inf)
assert seed_closure<1e-6 and abs(corrected_T-periods.mean())<0.05
print("Late-seed closure with corrected period:",seed_closure)
'''
ENVELOPE = '''fig,ax = plt.subplots(figsize=(7,4))
for stable,style in [(True,"-"),(False,"--")]:
    mask = valid & (branch.stable==stable)
    ax.plot(branch.parameters,np.where(mask,branch.states[:,1],np.nan),
        style,color=d_purple,label=("stable" if stable else "unstable")+" equilibrium")
for values,marker,label in [(cycle_min[:,1],"v","corrected cycle minimum"),
                            (cycle_max[:,1],"^","corrected cycle maximum")]:
    ax.plot(cycle_b,np.where(cycle_ok,values,np.nan),marker+"-",color=d_orange,label=label)
for b in crossings:
    ax.axvline(b,color="0.6",ls=":")
ax.set(xlim=(.2,1),xlabel="Substrate supply b",ylabel="Dimensionless substrate pool y")
ax.legend(fontsize=8); fig.tight_layout(); render_figure(fig,"p4-branches")'''
TRANSIENT = '''slow = integrate(.4,end=1800)
fig,axes = plt.subplots(1,2,figsize=(9,3.3),sharey=True)
for ax,window in zip(axes,[(0,100),(1200,1300)]):
    ax.plot(slow.t,slow.y[0],color=d_purple,label="x: product")
    ax.plot(slow.t,slow.y[1],color=d_green,ls="--",label="y: substrate")
    ax.legend(fontsize=9)
    ax.set(xlim=window,xlabel="Dimensionless time",title=f"b=0.4: display {window}")
axes[0].set_ylabel("Dimensionless pool size")
fig.tight_layout(); render_figure(fig,"p4-slow-transient")
print("b=0.4 ranges, t=300–600 / 1500–1800:",
    np.ptp(slow.y[:,(slow.t>=300)&(slow.t<=600)],axis=1),
    np.ptp(slow.y[:,slow.t>=1500],axis=1))'''


def make(instructor=False):
    cells=[]
    def md(id,text,private=False):
        cells.append(nb.v4.new_markdown_cell(text,id=id,metadata={"tags":["instructor-only"]} if private else {}))
    def code(id,text,private=False):
        cells.append(nb.v4.new_code_cell(text,id=id,metadata={"tags":["instructor-only"]} if private else {}))
    def section(i):
        title,minutes=SECTIONS[i-1]
        md(f'p4-{i}-heading',f'## P4.{i+4} {title}')
    md('p4-title', '# P4 — Dynamics and biological interpretation\n\n'
       + ('**Private instructor copy.** Facilitation copy; all scientific examples are also in the student edition.\n\n' if instructor else '**Student notebook.**\n\n')
       + 'Four hours after P1/P2. Four complete worked investigations connect biology, dynamics and parameter changes. '
       'These synthetic teaching calculations do not solve an assessed model.\n\n'
       '**Colab:** upload this notebook, choose a CPU runtime, and run setup. No Drive mount, assessment files, or repository clone is needed. '
       'Only Colab installs the reviewed package commit; local execution never installs. Save your own copy before editing.')
    code('p4-colab-install',BOOTSTRAP)
    md('p4-rendering-note','Students display figures inline by default. Instructors use `"both"` to display and export identical PNGs plus vector PDFs. '
       'This changes only the output destination. Versions and the package path are printed below.')
    code('p4-imports',IMPORTS.replace('FIGURE_OUTPUT_MODE = "inline"','FIGURE_OUTPUT_MODE = "both"') if instructor else IMPORTS)
    section(1)
    md('p4-recall',r'''P1 connected rates, nullclines, roots and local stability. P2 followed toggle equilibrium branches and a repressilator's retained oscillatory envelope. The Brusselator flow diagram made a shared reaction appear with opposite signs in two rate equations.

**Prediction stop:** can a steady state continue to exist after it stops attracting a trajectory? Distinguish the existence of a balance from recovery after a disturbance. A branch point and a cycle extremum have different meanings even when plotted on the same axis.

**New biological question:** why can increasing substrate supply start—and then stop—oscillations while a steady state still exists?''')
    section(2)
    md('p4-biology',r'''Use a **Selkov-type metabolic oscillator**, with state $[x,y]$ and dimensionless time:
\[
\dot x=-x+(a+x^2)y,\qquad \dot y=b-(a+x^2)y.
\]
Here $y\ge0$ is an effective substrate pool, $x\ge0$ an effective product/activator pool, $b>0$ substrate supply, and $a>0$ basal conversion. All quantities are dimensionless; a period is not a number of seconds.

Supply adds $b$ to $y$. Basal conversion $ay$ and product-activated conversion $x^2y$ both transfer pool from $y$ to $x$. Removal subtracts $x$ from $x$. Thus $\dot x+\dot y=b-x$: conversion redistributes pool, while supply and removal change the total.

The equations are [Che Fru et al. (2015), equation 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833657/). We use them as a teaching reduction of product activation and substrate depletion, not a detailed glycolytic reaction network or a calibrated cell model. The effective pools do not identify unique chemical species. The flow diagram is schematic; it omits enzymes, additional metabolites, spatial effects and stochasticity.

**Predict:** if product activation speeds conversion, what initially happens to substrate? What might then slow conversion?''')
    code('p4-flows',FLOW)
    code('p4-model-rhs',MODEL)
    code('p4-one-state',RATE)
    md('p4-rate-checkpoint',r'''**Worked checkpoint:** conversion is $(0.1+0.5^2)1=0.35$. Removal is $0.5$ and supply $0.6$, so the local arrow is $[-0.15,+0.25]$: product falls and substrate rises. These are instantaneous rates, not changes over an entire simulation step.''')
    section(3)
    md('p4-simulation-predict',r'''**Prediction stop:** compare $a=0.1$, $b=0.3,0.6,0.9$. Will stronger supply always give larger recurring activity? Hold initial state $[0.5,1.0]$, LSODA, $t\in[0,600]$, output spacing $0.05$, and tolerances $10^{-8}/10^{-10}$ fixed.

The adaptive solver chooses internal steps; output spacing specifies saved samples. Display early $0\le t\le60$ and late $300\le t\le360$ on common axes; analyse the full retained $300\le t\le600$ interval.''')
    code('p4-simulation',SIMULATE); code('p4-early',EARLY); code('p4-retained',RETAINED); code('p4-temporal-checks',METRICS)
    md('p4-temporal-meaning',r'''**Worked interpretation:** low and high supply recover to steady pools; intermediate supply retains recurring product activation and substrate depletion. This compares both states using the same protocol. A late range is a finite-window measurement; repeat the window and use corrected periodic orbits before calling it a stable cycle. A missing reliable period is reported as `nan`, not zero.''')
    section(4)
    md('p4-geometry-predict',r'''**Prediction stop:** how could a trajectory circle a steady state without reaching it? Build one portrait at $a=0.1,b=0.6$: sampled states → local arrows → both nullclines → validated root → trajectories. Normalise arrows only to reveal direction; their lengths then omit speed.''')
    code('p4-sampled-arrows',GRID)
    md('p4-nullcline-derivation',r'''Set one rate at a time to zero:
\[
\dot x=0\iff y=\frac{x}{a+x^2},\qquad
\dot y=0\iff y=\frac{b}{a+x^2}.
\]
The first balances product production and removal; the second balances substrate supply and consumption. On either curve the other state can still change. Since $a>0$, neither denominator vanishes; check each zero rate numerically before drawing intersections.''')
    code('p4-nullclines',NULLCLINES)
    md('p4-equilibrium-derivation',r'''Adding the two equilibrium equations gives $x^*=b$. Substitution gives $y^*=b/(a+b^2)$. This is a unique positive equilibrium for $a,b>0$. A numerical root needs a success flag **and** a small residual; agreement with the formula is an independent check. At $a=0.1,b=0.6$, $[x^*,y^*]=[0.6,1.304347826\ldots]$.''')
    code('p4-equilibrium',EQUILIBRIUM)
    md('p4-portrait-helper-note','Now wrap the already exposed layers for repeated plots. A hollow circle marks an equilibrium location; it does not encode stability. The orange path uses all retained samples. The three starts test behaviour from different states, without proving global attraction.')
    code('p4-portraits',PORTRAITS)
    md('p4-portrait-meaning','**Worked interpretation:** at intermediate supply the retained path surrounds the balance point. At low and high supply it contracts onto that point. The same $x$/$y$ axes make the temporal comparison geometrically interpretable. Trajectories can cross a nullcline; the corresponding component of motion changes sign there.')
    section(5)
    md('p4-jacobian-derivation',r'''For $q=a+x^2$,
\[
J(x,y)=\begin{pmatrix}-1+2xy&q\\-2xy&-q\end{pmatrix}.
\]
The $2xy$ term measures the local gain from product activation. At equilibrium,
\[
\operatorname{tr}J=-1+\frac{2b^2}{a+b^2}-(a+b^2),\quad \det J=a+b^2>0.
\]
Negative real eigenvalue parts imply local recovery; positive parts imply growth of some small disturbances. Nonzero imaginary parts imply local rotation. **Predict:** which of the three equilibria loses local attraction? Check the derivatives against finite differences before interpreting eigenvalues.''')
    code('p4-jacobian',JACOBIAN); code('p4-stability',STABILITY)
    md('p4-stability-meaning',r'''**Worked checkpoint:** the largest real parts at $b=0.3,0.6,0.9$ are about $-0.12132,+0.05261,-0.06489$. Both stability crossings occur near $b=0.4200,0.7897$; the positive determinant excludes a zero eigenvalue there. These are local Hopf candidates supported by the cycle checks below, not a full global bifurcation classification.

Increasing supply changes both the equilibrium pools and the balance of activation, depletion and removal. At intermediate supply activation can amplify a disturbance before substrate depletion turns it back; at higher supply the equilibrium regains local recovery. Test a **state** perturbation, keeping parameters fixed.''')
    code('p4-perturbations',PERTURBATIONS)
    md('p4-perturbation-meaning','The growing distance at $b=0.6$ eventually leaves the linear neighbourhood and saturates. Linear eigenvalues describe the initial response, not that final amplitude. Very small distances at stable conditions reach the numerical error floor; do not fit a decay rate there.')
    section(6)
    md('p4-branch-predict','**Prediction stop:** would a final-state sweep show the repelling equilibrium? Continuation corrects $f(z;b)=0$, whereas integration follows an initial state. Use convergence flags and residuals together. A failed correction remains a gap, and solid/dashed lines distinguish local stability.')
    code('p4-equilibrium-branch',BRANCH)
    md('p4-period-note','Peak timing estimates the recurring product-activation interval. Prominence $0.05$ is appropriate for the worked large cycle, not every possible trace. Compute periods from all retained samples; the figure displays only 300–340. Variation at the output spacing scale is expected.')
    code('p4-peaks',PEAKS)
    md('p4-periodic-note','A periodic-orbit correction enforces return plus a phase condition. Use two interpolated late product maxima to seed a full cycle, then continue outward from $b=0.6$ to $0.50,0.55,0.65,0.70$. The existing package reports extrema, convergence and Floquet multipliers. One multiplier is near 1 because shifting phase stays on the orbit; the other must have magnitude below 1 for transverse attraction. A flag alone does not exclude correction to an equilibrium: check nonzero amplitude, period, closure and time-domain agreement in validation.')
    code('p4-periodic',PERIODIC); code('p4-periodic-checks',PERIODIC_CHECKS); code('p4-envelope',ENVELOPE)
    md('p4-envelope-meaning','**Worked interpretation:** the purple curve is a substrate **balance**; orange extrema are recurring substrate **minima and maxima**, in the same units. Intermediate supply supports stable periodic samples around a repelling equilibrium. The five corrected samples do not reach either onset, so the plot stops at the computed points. It neither implies cycles outside that range nor proves that all solutions have been found.')
    md('p4-transient-note','**Optional diagnostic:** b=0.4 lies near the lower crossing. Predict whether its early peaks persist, then compare much later windows. Near-zero decay rates demand more time; damping is not a settled cycle.')
    code('p4-slow-transient',TRANSIENT)
    section(7)
    md('p4-transfer-prompt',r'''Fix $b=0.6$ and compare basal conversion $a=0.08$ and $0.16$. **Predict before calculating:** which change could suppress recurring activation? Explain how basal conversion changes the competition with product feedback.

The complete worked comparison below follows the same workflow: matched early/retained traces of **both** states, complete phase portraits, equilibrium residual and Jacobian checks, then a supported biological claim. Use the same initial state, axes and numerical protocol. The complete calculation follows. If you attempt continuation, vary `a` explicitly and keep `b` fixed. Do not assume a cycle exists at either new condition.''')
    code('p4-transfer-starter', '''transfer_b = 0.6
transfer_a = [0.08,0.16]
# Predict the response, then run the complete comparison below.
transfer_results = {}
''')
    md('p4-transfer-hints',r'''<details><summary>Reasoning 1 — match the protocol</summary>
Call `integrate` with named `b=transfer_b` and `a=...`; retain `sol.t>=300`. Keep all axes and windows matched.
</details>
<details><summary>Reasoning 2 — validate the balance</summary>
The formula `equilibrium(b,a)` still applies. Evaluate the RHS residual and `jacobian` with both parameters explicitly supplied.
</details>
<details><summary>Reasoning 3 — recompute the geometry</summary>
`draw_portrait` accepts `a`. Both nullclines change. Distinguish a transient range from a corrected periodic envelope and explain one limitation.
</details>''')
    code('p4-basal-comparison', '''fig,axes = plt.subplots(2,2,figsize=(9,6))
for j,a in enumerate(transfer_a):
    sol = integrate(b=transfer_b,a=a)
    z = equilibrium(transfer_b,a)
    params = {"a":a,"b":transfer_b}
    residual = np.linalg.norm(selkov(0.,z,params),np.inf)
    eig = np.linalg.eigvals(jacobian(z,params))
    assert residual<1e-10
    assert np.allclose(jacobian(z,params),numerical_jacobian(selkov,z,params),atol=1e-7)
    transfer_results[a] = dict(residual=residual,eigenvalues=eig,
    retained_range=np.ptp(sol.y[:,sol.t>=300],axis=1))
    axes[0,j].plot(sol.t,sol.y[0],color=d_purple,label="x")
    axes[0,j].plot(sol.t,sol.y[1],color=d_green,ls="--",label="y")
    axes[0,j].set(xlim=(300,360),ylim=(0,2.7),xlabel="Dimensionless time",title=f"a={a}")
    draw_portrait(axes[1,j],transfer_b,a)
axes[0,0].set_ylabel("Dimensionless pool size"); axes[0,1].legend()
fig.tight_layout(); p4_render_rows(fig,"p4-basal-comparison"); render_figure(fig,"p4-basal-comparison")
print(transfer_results)
fig,axes = plt.subplots(1,2,figsize=(9,3.3),sharex=True,sharey=True)
for ax,a in zip(axes,transfer_a):
    sol = integrate(b=transfer_b,a=a)
    ax.plot(sol.t,sol.y[0],color=d_purple,label="x")
    ax.plot(sol.t,sol.y[1],color=d_green,ls="--",label="y")
    ax.set(xlim=(0,60),ylim=(0,2.7),xlabel="Dimensionless time",title=f"a={a}")
axes[0].set_ylabel("Dimensionless pool size"); axes[-1].legend()
fig.tight_layout(); render_figure(fig,"p4-basal-comparison-early")''')
    md('p4-basal-comparison-answer',r'''**Worked interpretation:** $a=0.08$ has leading real part about $+0.09818$ and retains a cycle; $a=0.16$ has leading real part about $-0.06769$ and recovers. Increasing basal conversion in this matched example suppresses the instability; this is a result of the teaching equations, not evidence of a specific drug effect. Ask students to explain both pool traces, not just quote a sign. Common errors: leaving `a=.1` in a helper, perturbing a parameter instead of a state, or using a short transient as the envelope.''')
    section(8)
    md('p4-argument',r'''Build an argument: **observation → numerical check → biological interpretation → limitation**.

Worked example: at $a=0.1$, matched changes in $b$ produce steady–recurring–steady activity. Retained windows, local stability and corrected periodic samples support this pattern. Product activation and substrate depletion provide a mechanism within the model. Effective pools and uncalibrated time prevent a claim about a particular cell or measured period.

Repair: “the first few peaks prove a stable cycle”; “an unstable equilibrium has disappeared”; “equal arrow lengths mean equal metabolic rates.”

For related work, state the comparison axis first. Compare feedback law with feedback law, pool units with pool units, and empirical evidence with empirical evidence. Do not compare our synthetic period with a measured period in seconds without a time calibration. A missing empirical test is **not yet evaluated**.''')
    md('p4-worksheet',r'''### Coursework investigation worksheet

| Decision | Your next investigation |
|---|---|
| Biological question and assigned paper/case | |
| Exact equations, units and source page | |
| Assigned free parameter; biological meaning | |
| Initial states and matched simulation protocol | |
| Retained window and settling checks | |
| Nullclines, roots, residuals and local stability | |
| Equilibrium/periodic branches needed; failure checks | |
| Literature comparison axis and evidence still needed | |
| Supported biological claim and limitation | |
| Next independent action | |

Verify your allocation against the lecturer's brief and original paper: Dupont—beta; Hasty—dimensionless model, gamma_x/gamma_y/alpha by case; Morris–Lecar—I or g_Ca by case; Prescott/Sejnowski—I_stim and assigned excitability class. These models are not analysed here. Resolve equation/caption ambiguities from sources.

The supplied brief sets a maximum of 12 pages including references, with the numerical-methods appendix outside that limit; include a code repository link and AI usage statement. It permits AI for spelling/grammar correction of your own writing, not extended contributions. Lecturer-provided exercises do not broaden that permission. Check the current course brief before submission.

Record parameters, initial states, tolerances, retained windows, continuation settings, runtime versions and failed points. Find primary sources for your specific biological claim rather than targeting a reference count.

**Exit ticket:** one result you can explain, one numerical check you still need, and your next independent action.''')
    from p4_worked_models import cells as worked_cells
    from p4_concepts import concept_cells
    insertion=next(i for i,c in enumerate(cells) if c.id=='p4-1-heading')
    cells[insertion:insertion]=concept_cells()+worked_cells()
    n=nb.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'},'semtm0009':{'audience':'instructor' if instructor else 'student','practical':'P4','reviewed_package_ref':PACKAGE_REF}})
    nb.validate(n)
    return n


def main():
    for audience in ['student','instructor']:
        nb.write(make(audience=='instructor'),ROOT/'notebooks'/audience/(SLUG+'.ipynb'))
    # Slides consume exact snippets from executable cells; never generate slide prose.
    listing_ids=['p4-model-rhs','p4-one-state','p4-simulation','p4-equilibrium',
                 'p4-jacobian','p4-equilibrium-branch','p4-periodic']
    directory=ROOT/'src/listings'; directory.mkdir(exist_ok=True)
    for cell in make().cells:
        if cell.id in listing_ids:
            (directory/(cell.id+'.py')).write_text(cell.source+'\n')

if __name__=='__main__':
    main()
