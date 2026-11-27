"""Complete P4 genetic and neuronal investigations; consumed by the P4 generator."""
import nbformat as nb


def cells():
    result=[]
    def md(key,text): result.append(nb.v4.new_markdown_cell(text,id=key))
    def code(key,text): result.append(nb.v4.new_code_cell(text,id=key))
    md('p4-toggle-heading',r'''## P4.2 Toggle switch: memory and switching

**55 minutes.** Ask whether the same environment can support two persistent expression states. Mutual repression provides effective positive feedback: increasing one protein suppresses its opponent, releasing its own production from repression.

Use $\dot u=\alpha_1/(1+v^2)-u$, $\dot v=3/(1+u^2)-v$. Protein levels, time and production parameters are dimensionless. First-order loss includes effective degradation/dilution. The Hill exponent is two in this P4 variant; P2 used a different parameter set. These are simplified teaching equations, not a fit to the Gardner experiment ([source](https://doi.org/10.1038/35002131)).

At a fixed parameter, change the **initial state** to test basins. To investigate a changed environment, vary the **parameter** and recompute both equilibria and trajectories. These questions must not be mixed.''')
    code('p4-worked-figure-style',r'''plt.rcParams.update({'font.size':14})
def p4_render_rows(fig,stem):
    # Independent row assets improve slide legibility; notebook retains the matrix.
    import copy
    fig.canvas.draw()
    ncols=len(fig.axes)//2
    for row in range(2):
        single=copy.deepcopy(fig)
        single.set_layout_engine(None)
        selected=single.axes[row*ncols:(row+1)*ncols]
        for ax in list(single.axes):
            if ax not in selected: single.delaxes(ax)
        single.set_size_inches(fig.get_size_inches()[0],3.6)
        for j,ax in enumerate(selected):
            ax.set_position([.075+j*(.91/ncols),.22,.78/ncols,.64])
            ax.tick_params(labelbottom=True)
        render_figure(single,stem+f'-row{row+1}')''')
    code('p4-toggle-model',r'''def p4_toggle(t,z,p):
    u,v=z
    return np.array([p['alpha1']/(1+v*v)-u,3/(1+u*u)-v])
def p4_toggle_jac(z,p):
    u,v=z
    return np.array([[-1,-2*p['alpha1']*v/(1+v*v)**2],[-6*u/(1+u*u)**2,-1]])
def p4_run(rhs,z,p,end=200,step=.05):
    sol=solve_ivp(lambda t,z:rhs(t,z,p),(0,end),z,
        t_eval=np.linspace(0,end,int(end/step)+1),method='LSODA',rtol=1e-8,atol=1e-10)
    assert sol.success and np.isfinite(sol.y).all()
    return sol
def toggle_alpha(u): return u*(1+(3/(1+u*u))**2)
def toggle_slope(u): return 1+9/(1+u*u)**2-36*u*u/(1+u*u)**3
fold_u=np.array([brentq(toggle_slope,.3,1),brentq(toggle_slope,1,3)])
fold_alpha=toggle_alpha(fold_u)
assert np.allclose(sorted(fold_alpha),[2.7007936383,3.5424074398],atol=1e-8)
toggle_roots=np.array([[.38196601125,2.61803398875],[1.21341166276]*2,[2.61803398875,.38196601125]])
for z in toggle_roots:
    assert np.linalg.norm(p4_toggle(0,z,{'alpha1':3}),np.inf)<1e-9
    assert np.max(abs(p4_toggle_jac(z,{'alpha1':3})-numerical_jacobian(p4_toggle,z,{'alpha1':3})))<1e-6
    print('toggle equilibrium, eigenvalues:',z,np.linalg.eigvals(p4_toggle_jac(z,{'alpha1':3})))
assert sum(np.max(np.linalg.eigvals(p4_toggle_jac(z,{'alpha1':3})).real)<0 for z in toggle_roots)==2
for u,a in zip(fold_u,fold_alpha):
    assert abs(np.linalg.det(p4_toggle_jac([u,3/(1+u*u)],{'alpha1':a})))<1e-8
print('fold production rates:',fold_alpha)''')
    md('p4-toggle-geometry-note',r'''Set each rate to zero: $u=\alpha_1/(1+v^2)$ and $v=3/(1+u^2)$. On one nullcline only one protein is instantaneously balanced. Both rates vanish at their intersections. Root residuals test whether a numerical intersection really solves both equations.

At $\alpha_1=3$ the low-$u$/high-$v$ and high-$u$/low-$v$ equilibria attract nearby states. The middle equilibrium is a saddle: one direction contracts, another expands. The line $u=v$ is invariant only at this symmetric parameter and separates the two basins. A nullcline is generally **not** a basin boundary. The saddle is not a third stable biological fate.''')
    code('p4-toggle-figures',r'''fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
xx=np.linspace(0,3.3,300); U,V=np.meshgrid(np.linspace(0,3.3,18),np.linspace(0,3.3,18))
du=3/(1+V*V)-U; dv=3/(1+U*U)-V; speed=np.maximum(np.hypot(du,dv),1e-12)
axes[1].quiver(U,V,du/speed,dv/speed,color='0.7')
axes[1].plot(3/(1+xx*xx),xx,label='du/dt=0',color=d_purple)
axes[1].plot(xx,3/(1+xx*xx),label='dv/dt=0',color=d_green,ls='--')
axes[1].plot(xx,xx,':',color='black',label='symmetric basin boundary')
for initial,color in [([.2,2.8],d_purple),([2.8,.2],d_green)]:
    sol=p4_run(p4_toggle,initial,{'alpha1':3},end=40)
    axes[0].plot(sol.t,sol.y[0],color=color,label=f'u; start {initial}')
    axes[0].plot(sol.t,sol.y[1],color=color,ls='--',label='v, same start')
    axes[1].plot(*sol.y,color=color,lw=2)
for j,z in enumerate(toggle_roots):
    axes[1].scatter(*z,color=d_red if j==1 else 'black',marker='x' if j==1 else 'o',s=60,zorder=5)
axes[0].set(xlabel='Dimensionless time',ylabel='Scaled protein',title='Same parameters; different starts')
axes[1].set(xlabel='u',ylabel='v',xlim=(0,3.3),ylim=(0,3.3),title='Two attracting expression states')
for ax in axes: ax.legend(fontsize=10)
render_figure(fig,'p4-toggle-memory')
# Exact equilibrium parameterization follows stable and unstable segments through folds.
u=np.linspace(.001,6,1500); v=3/(1+u*u); alpha=toggle_alpha(u)
stable=np.array([np.linalg.eigvals(p4_toggle_jac(z,{'alpha1':a})).real.max()<0 for z,a in zip(np.c_[u,v],alpha)])
fig,ax=plt.subplots(figsize=(7.5,4),layout='constrained')
for flag,style,label in [(True,'-','stable equilibrium'),(False,'--','saddle equilibrium')]:
    ax.plot(np.where(stable==flag,alpha,np.nan),np.where(stable==flag,u,np.nan),style,color='black',label=label)
for values,color,label,z in [(np.linspace(.5,6,100),d_purple,'increasing sweep',[.05,3]),(np.linspace(6,.5,100),d_green,'decreasing sweep',[6,.1])]:
    ys=[]
    for a in values:
        sol=p4_run(p4_toggle,z,{'alpha1':a},end=250,step=.5); z=sol.y[:,-1]; ys.append(z[0])
    ax.plot(values,ys,color=color,lw=1.6,label=label)
ax.scatter(fold_alpha,fold_u,color=d_red,zorder=6,label='validated folds')
ax.set(xlabel='alpha1 (dimensionless)',ylabel='Equilibrium / settled u',xlim=(.5,6),ylim=(0,6.3),title='Branches and finite-duration warm-start sweeps')
ax.legend(fontsize=10); render_figure(fig,'p4-toggle-hysteresis')
fig,axes=plt.subplots(2,1,figsize=(8,5),sharex=True,layout='constrained')
z=np.array([.2,2.8]); pulse_joins=[]
for j,a in enumerate([3.,6.,3.,.5,3.]):
    sol=p4_run(p4_toggle,z,{'alpha1':a},end=40)
    assert np.allclose(sol.y[:,0],z); pulse_joins.append(sol.y[:,0].copy()); z=sol.y[:,-1].copy()
    axes[0].plot(sol.t+40*j,sol.y[0],color=d_purple,label='u' if j==0 else None)
    axes[0].plot(sol.t+40*j,sol.y[1],color=d_green,ls='--',label='v' if j==0 else None)
    axes[1].plot([40*j,40*(j+1)],[a,a],color='black')
axes[0].legend();axes[0].set(ylabel='Scaled proteins',title='Parameter pulses; continuous protein states')
axes[1].set(xlabel='Dimensionless time',ylabel='alpha1');render_figure(fig,'p4-toggle-pulses')''')
    md('p4-toggle-meaning',r'''The stable and saddle branches meet at folds. Outside the bistable interval only one attracting expression balance remains. Increasing and decreasing production therefore give different switching thresholds: history matters. The sweeps are finite-duration trajectories, not a proof of the exact quasistatic thresholds; folds are located independently from the equilibrium equations and zero eigenvalue.

During a parameter pulse, the vector field and equilibrium locations change immediately, but protein concentrations remain continuous. Returning to $\alpha_1=3$ restores the original landscape, yet the trajectory can now lie in the other basin. This is a model of biological memory, not evidence that an arbitrary inducer implements precisely this production-rate intervention. Contrast changing the landscape with perturbing a state in a fixed landscape.''')
    md('p4-repressilator-heading',r'''## P4.3 Repressilator: rhythms and Hopf

**60 minutes.** A three-gene repression ring provides delayed negative feedback. Use $\dot p_1=\alpha/(1+p_3^3)-p_1$, with cyclic permutations for $p_2,p_3$. All states and time are dimensionless; basal production is zero. The three-protein reduction omits explicit mRNA and is not the original six-state experimental model ([Elowitz and Leibler](https://doi.org/10.1038/35002125)).

At a fixed production rate, each protein rises as its repressor falls, then represses the next protein. A sustained rhythm requires the full nonlinear feedback to repeatedly return the system, rather than simply a complex eigenvalue.''')
    code('p4-rep-model',r'''def p4_rep(t,z,p): return p['alpha']/(1+np.asarray(z)[[2,0,1]]**3)-z
def rep_balance(a):
    s=brentq(lambda s:s*(1+s**3)-a,0,a+1)
    return np.repeat(s,3)
def rep_jac(z,p):
    J=-np.eye(3)
    for i,j in [(0,2),(1,0),(2,1)]: J[i,j]=-3*p['alpha']*z[j]**2/(1+z[j]**3)**2
    return J
rep_H=3*np.cbrt(2.)
rep_solutions={a:p4_run(p4_rep,[.2,1.3,2.1],{'alpha':a},end=1200,step=.1) for a in [1.,3.5,4.2,10.]}
for a in rep_solutions:
    z=rep_balance(a); assert np.linalg.norm(p4_rep(0,z,{'alpha':a}),np.inf)<1e-9
    assert np.max(abs(rep_jac(z,{'alpha':a})-numerical_jacobian(p4_rep,z,{'alpha':a})))<1e-6
print('linear crossing alpha:',rep_H,'eigenvalues:',np.linalg.eigvals(rep_jac(rep_balance(rep_H),{'alpha':rep_H})))
fig,axes=plt.subplots(2,2,figsize=(10,6),sharex=True,sharey=True,layout='constrained')
for ax,(a,sol) in zip(axes.flat,rep_solutions.items()):
    for y,label,color in zip(sol.y,['p1','p2','p3'],[d_purple,d_green,d_orange]): ax.plot(sol.t,y,label=label,color=color)
    ax.set(xlim=(1000,1040),xlabel='Dimensionless time',ylabel='Scaled protein',title=f'alpha={a}')
axes.flat[-1].legend();p4_render_rows(fig,'p4-rep-traces');render_figure(fig,'p4-rep-traces')
fig=plt.figure(figsize=(10,4.5),layout='constrained');a3=fig.add_subplot(121,projection='3d');a2=fig.add_subplot(122)
for a,color in [(1.,d_green),(10.,d_purple)]:
    sol=rep_solutions[a]; keep=sol.t>=1000
    a3.plot(*sol.y[:,keep],color=color,label=f'alpha={a}')
    a2.plot(sol.y[0,keep],sol.y[1,keep],color=color,label=f'alpha={a}')
    a3.scatter(*rep_balance(a),color=color,marker='x');a2.scatter(*rep_balance(a)[:2],color=color,marker='x')
a3.set(xlabel='p1',ylabel='p2',zlabel='p3',title='Full phase space');a2.set(xlabel='p1',ylabel='p2',title='Projection: p3 omitted');a2.legend()
render_figure(fig,'p4-rep-space')''')
    md('p4-hopf-explanation',r'''The unique symmetric balance has $p_1=p_2=p_3=s$, where $\alpha=s(1+s^3)$. Define $k=3s^3/(1+s^3)$. Its eigenvalues are

$$-1-k,\qquad -1+k/2\pm i\sqrt{3}k/2.$$

The real eigenvalue remains negative. The pair crosses at $k=2$, giving $s=\sqrt[3]{2}$ and $\alpha=3\sqrt[3]{2}$. The nonzero imaginary part is $\sqrt3$: the local rotation period is $2\pi/\sqrt3$, in dimensionless time. The pair crosses transversely because $k$ increases with $s$ and $s$ increases with $\alpha$.

A negative real part means a small displacement spirals back; positive means its oscillatory component initially grows. The nonlinear terms decide whether a nearby periodic branch exists, its stability and amplitude. The linear crossing identifies a **Hopf candidate**; the calculations below provide separate evidence of attracting cycles. They do not compute a first Lyapunov coefficient or establish criticality. A stable focus can ring without a stable limit cycle, and an unstable equilibrium can still exist at the centre of a cycle.

For a three-state system, setting one derivative to zero defines a surface. Two nullcline curves on a two-coordinate projection do not describe the full dynamics. Projection crossings can hide different third coordinates.''')
    code('p4-rep-branches',r'''aa=np.linspace(1,10,250); ss=np.array([rep_balance(a)[0] for a in aa]); kk=3*ss**3/(1+ss**3)
fig,axes=plt.subplots(1,2,figsize=(11,3.7),layout='constrained')
for stable,style in [(True,'-'),(False,'--')]:
    mask=(-1+kk/2<0)==stable
    axes[0].plot(np.where(mask,aa,np.nan),np.where(mask,ss,np.nan),style,color='black',label='stable balance' if stable else 'unstable balance')
axes[1].plot(aa,-1+kk/2,color=d_purple);axes[1].axhline(0,color='black',ls=':')
for ax in axes: ax.axvline(rep_H,color=d_red,ls=':',label='linear crossing' if ax==axes[0] else None)
# Correct genuine cycles at explicitly sampled production rates, away from onset.
from scipy.signal import find_peaks
sol=rep_solutions[10.]; ids,_=find_peaks(sol.y[0],prominence=.5)
start,end=ids[-3:-1]; seed=sol.y[:,start:end+1]; seed_t=sol.t[start:end+1]-sol.t[start]
# Each sample is independently seeded; coarse parameter jumps can defeat shooting.
from types import SimpleNamespace
from scipy.optimize import root
orbit_parameters=np.array([10.,8.,6.,5.,4.2])
orbit_min=[]; orbit_max=[]; orbit_period=[]; orbit_mu=[]; orbit_closure=[]
for a in orbit_parameters:
    par={'alpha':float(a)}
    def maximum(t,z): return p4_rep(t,z,par)[0]
    maximum.direction=-1
    settled=solve_ivp(lambda t,z:p4_rep(t,z,par),(0,1200),[.2,1.3,2.1],
        method='DOP853',rtol=1e-10,atol=1e-12,events=maximum,dense_output=True)
    assert settled.success and len(settled.t_events[0])>20
    events=settled.t_events[0]; time_period=float(np.mean(np.diff(events[-10:])))
    initial=settled.sol(events[-1])
    def closure(q):
        z=q[:3]; T=np.exp(q[-1])
        shot=solve_ivp(lambda t,z:p4_rep(t,z,par),(0,T),z,
            method='DOP853',rtol=1e-11,atol=1e-13)
        assert shot.success
        return np.r_[shot.y[:,-1]-z,p4_rep(0,z,par)[0]]
    corrected=root(closure,np.r_[initial,np.log(time_period)])
    error=float(np.linalg.norm(closure(corrected.x),np.inf))
    assert corrected.success and error<1e-8
    z=corrected.x[:3]; T=float(np.exp(corrected.x[-1]))
    assert abs(T-time_period)<1e-6
    def variational(t,q):
        return np.r_[p4_rep(t,q[:3],par),(rep_jac(q[:3],par)@q[3:].reshape(3,3)).ravel()]
    orbit=solve_ivp(variational,(0,T),np.r_[z,np.eye(3).ravel()],
        t_eval=np.linspace(0,T,4001),method='DOP853',rtol=1e-11,atol=1e-13)
    assert orbit.success and np.linalg.norm(orbit.y[:3,-1]-z,np.inf)<1e-7
    assert np.all(np.ptp(orbit.y[:3],axis=1)>.01)
    multipliers=np.linalg.eigvals(orbit.y[3:,-1].reshape(3,3))
    neutral=np.argmin(abs(multipliers-1))
    assert abs(multipliers[neutral]-1)<1e-5 and np.max(np.delete(abs(multipliers),neutral))<1
    orbit_min.append(orbit.y[:3].min(axis=1));orbit_max.append(orbit.y[:3].max(axis=1))
    orbit_period.append(T);orbit_mu.append(multipliers);orbit_closure.append(error)
rep_orbits=SimpleNamespace(parameters=orbit_parameters,minima=np.array(orbit_min),
    maxima=np.array(orbit_max),periods=np.array(orbit_period),
    floquet_multipliers=np.array(orbit_mu),converged=np.ones(5,dtype=bool))
assert np.all(rep_orbits.converged)
print('Independently corrected periodic samples:',list(zip(orbit_parameters,orbit_period,orbit_closure)))
for i,a in enumerate(rep_orbits.parameters):
    if not rep_orbits.converged[i]: continue
    assert np.ptp([rep_orbits.minima[i,0],rep_orbits.maxima[i,0]])>.01
    mu=rep_orbits.floquet_multipliers[i]; neutral=np.argmin(abs(mu-1))
    assert abs(mu[neutral]-1)<1e-3 and np.max(np.delete(abs(mu),neutral))<1-1e-5
    for values in [rep_orbits.minima,rep_orbits.maxima]: axes[0].scatter(a,values[i,0],color=d_orange,s=25)
axes[0].set(ylabel='p1: balance / periodic extrema',xlabel='alpha',title='Equilibria and periodic samples');axes[0].legend(fontsize=10)
axes[1].set(xlabel='alpha',ylabel='Real part of complex pair');render_figure(fig,'p4-rep-branches')
keep=sol.t>=1000; ip,_=find_peaks(sol.y[0,keep],prominence=.5); periods=np.diff(sol.t[keep][ip])
assert len(periods)>5
print('alpha=10 retained peak period mean/std:',periods.mean(),periods.std())''')
    code('p4-rep-independent-closure',r'''from scipy.optimize import root
rep_closure_checks=[]
for j,a in enumerate(rep_orbits.parameters):
    if not rep_orbits.converged[j]: continue
    check=p4_run(p4_rep,[.2,1.3,2.1],{'alpha':float(a)},end=1200,step=.02)
    peaks,_=find_peaks(check.y[0],prominence=.01)
    assert len(peaks)>5
    guess=check.y[:,peaks[-1]]
    def residual(q):
        z=q[:3]; T=np.exp(q[3])
        out=solve_ivp(lambda t,z:p4_rep(t,z,{'alpha':float(a)}),(0,T),z,method='DOP853',rtol=1e-10,atol=1e-12)
        assert out.success
        return np.r_[out.y[:,-1]-z,p4_rep(0,z,{'alpha':float(a)})[0]]
    corrected=root(residual,np.r_[guess,np.log(rep_orbits.periods[j])])
    closure=float(np.linalg.norm(residual(corrected.x),np.inf))
    assert corrected.success and closure<1e-7
    T=float(np.exp(corrected.x[-1]))
    assert abs(T-rep_orbits.periods[j])<1e-3
    assert abs(T-np.mean(np.diff(check.t[peaks[-6:]])))<.03
    rep_closure_checks.append((float(a),closure,T))
print('independent periodic closure checks:',rep_closure_checks)''')
    md('p4-rep-meaning',r'''The balance persists across the crossing, but loses the ability to restore all small disturbances. At high production, the protein peaks occur in sequence, representing recurring release and repression rather than steady co-expression. Periodic extrema answer “how far does this protein repeatedly rise and fall?”, while an equilibrium branch answers “where are its instantaneous production and removal balanced?”. Neither axis is time.

The orange points are corrected periodic samples, not the entire branch. No line connects them to the linear threshold. One Floquet multiplier is near one because shifting phase stays on the same orbit; the others test attraction transverse to the orbit. Period measures use retained peaks, not early transients. Near onset, weak decay/growth requires longer simulation before interpreting apparent persistence. A dimensionless rhythm does not predict an experimental period without calibration.''')
    md('p4-neuron-heading',r'''## P4.4 FitzHugh–Nagumo: excitability

**40 minutes.** Use a distinct neuronal example to practise the techniques needed for assigned neuronal models:

$$\dot v=v-v^3/3-w+I,\qquad \dot w=0.08(v+0.7-0.8w).$$

$v$ is a dimensionless voltage-like excitation state; $w$ is slow recovery; $I$ is applied drive. Positive feedback in excitation competes with delayed negative feedback through recovery. This phenomenological model does not resolve specific ionic conductances or measured millivolts ([FitzHugh](https://pmc.ncbi.nlm.nih.gov/articles/PMC1366333/)). It is neither an assessed Morris–Lecar model nor a Prescott/Sejnowski solution.

Nullclines are $w=v-v^3/3+I$ and $w=(v+0.7)/0.8$. Their intersection satisfies $I=(v+0.7)/0.8-v+v^3/3$. Differentiate: $dI/dv=0.25+v^2>0$, so the equilibrium is unique for each current. Unique does not mean attracting.''')
    code('p4-neuron-analysis',r'''def p4_fhn(t,z,p):
    v,w=z
    return np.array([v-v**3/3-w+p['I'],.08*(v+.7-.8*w)])
def fhn_balance(I):
    v=brentq(lambda v:(v+.7)/.8-v+v**3/3-I,-4,4)
    return np.array([v,(v+.7)/.8])
def fhn_jac(z,p): return np.array([[1-z[0]**2,-1],[.08,-.064]])
fhn_solutions={I:p4_run(p4_fhn,[-1,1],{'I':I},end=1000,step=.1) for I in [0.,.5,1.6]}
fig,axes=plt.subplots(2,3,figsize=(11,6.5),sharex='row',sharey='row',layout='constrained')
vv=np.linspace(-2.5,2.5,500); V,W=np.meshgrid(np.linspace(-2.5,2.5,20),np.linspace(-1,3.2,20))
for j,(I,sol) in enumerate(fhn_solutions.items()):
    z=fhn_balance(I); assert -2.5<z[0]<2.5 and -1<z[1]<3.2
    J=fhn_jac(z,{'I':I}); eig=np.linalg.eigvals(J)
    assert np.linalg.norm(p4_fhn(0,z,{'I':I}),np.inf)<1e-9
    assert np.max(abs(J-numerical_jacobian(p4_fhn,z,{'I':I})))<1e-6
    axes[0,j].plot(sol.t,sol.y[0],label='v',color=d_purple);axes[0,j].plot(sol.t,sol.y[1],label='w',ls='--',color=d_green)
    axes[0,j].set(xlim=(800,1000),xlabel='Dimensionless time',title=f'I={I}')
    dv=V-V**3/3-W+I;dw=.08*(V+.7-.8*W);speed=np.maximum(np.hypot(dv,dw),1e-12)
    ax=axes[1,j];ax.quiver(V,W,dv/speed,dw/speed,color='0.8')
    ax.plot(vv,vv-vv**3/3+I,color=d_purple,label='dv/dt=0');ax.plot(vv,(vv+.7)/.8,color=d_green,ls='--',label='dw/dt=0')
    ax.plot(*sol.y,color='black',lw=.8);ax.scatter(*z,marker='o' if eig.real.max()<0 else 'x',color=d_red,s=60)
    ax.set(xlabel='v',xlim=(-2.5,2.5),ylim=(-1,3.2))
    print('FHN current, equilibrium, eigenvalues:',I,z,eig)
axes[0,0].set_ylabel('v / w (dimensionless)');axes[1,0].set_ylabel('w');axes[0,-1].legend();axes[1,-1].legend(fontsize=10)
p4_render_rows(fig,'p4-neuron-panels');render_figure(fig,'p4-neuron-panels')
vv=np.linspace(-1.6,1.6,500); ii=(vv+.7)/.8-vv+vv**3/3
lead=np.array([np.linalg.eigvals(fhn_jac([v,0],{})).real.max() for v in vv])
fig,axes=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for stable,style in [(True,'-'),(False,'--')]:
    mask=(lead<0)==stable;axes[0].plot(np.where(mask,ii,np.nan),np.where(mask,vv,np.nan),style,color='black')
for v in [-np.sqrt(.936),np.sqrt(.936)]:
    I=(v+.7)/.8-v+v**3/3;axes[0].scatter(I,v,color=d_red);print('FHN linear crossing:',I)
for current,trajectory in fhn_solutions.items():
    retained=trajectory.y[0,trajectory.t>=800]
    axes[0].scatter([current,current],[retained.min(),retained.max()],color=d_orange,s=25,
        label='retained v extrema' if current==0 else None)
axes[0].legend(fontsize=10)
z=fhn_balance(0)
for kick,color in [(.1,d_green),(.8,d_purple)]:
    sol=p4_run(p4_fhn,z+[kick,0],{'I':0},end=150)
    axes[1].plot(sol.t,sol.y[0],color=color,label=f'v kick +{kick}')
axes[0].set(xlabel='Applied drive I',ylabel='v: balance / retained extrema',xlim=(0,1.8),title='Solid: attracting; dashed: repelling')
axes[1].set(xlabel='Dimensionless time',ylabel='v',title='Fixed I=0; different state perturbations');axes[1].legend()
render_figure(fig,'p4-neuron-excitability')''')
    code('p4-neuron-current-step',r'''fig,axes=plt.subplots(2,1,figsize=(8,5),sharex=True,layout='constrained')
z=fhn_balance(0); offset=0.; fhn_step_continuity=[]
for j,(I,duration) in enumerate([(0.,60.),(.5,200.),(0.,200.)]):
    previous=z.copy(); sol=p4_run(p4_fhn,z,{'I':I},end=duration)
    error=float(np.max(abs(sol.y[:,0]-previous))); assert error<1e-12
    fhn_step_continuity.append(error)
    axes[0].plot(sol.t+offset,sol.y[0],color=d_purple,label='v' if j==0 else None)
    axes[0].plot(sol.t+offset,sol.y[1],color=d_green,ls='--',label='w' if j==0 else None)
    axes[1].plot([offset,offset+duration],[I,I],color='black')
    z=sol.y[:,-1].copy(); offset+=duration
axes[0].set(ylabel='v / w',title='Current steps with continuous neuronal states');axes[0].legend()
axes[1].set(xlabel='Dimensionless time',ylabel='Applied current I')
render_figure(fig,'p4-neuron-current-step')''')
    md('p4-neuron-meaning',r'''At low drive, small perturbations decay; a larger perturbation makes a large excursion before slow recovery restores rest. This is **excitability**, not sustained firing. At intermediate constant drive, the state repeatedly traverses excitation and recovery: repetitive firing. High drive in this example restores an attracting elevated equilibrium; a large constant $v$ is not a spike train.

The Jacobian is $\left(\begin{smallmatrix}1-v^{*2}&-1\\0.08&-0.064\end{smallmatrix}\right)$. Its trace vanishes at $v^*=\pm\sqrt{0.936}$ with positive determinant, giving linear crossings $I\approx0.33128,1.41872$. A time trace alone does not locate a bifurcation or prove its nonlinear type. The same applied current can affect different neuron models differently; do not copy these thresholds or assign all three coursework excitability classes from this illustration.

To model a current step, split integration at the change and start the next segment from the final $(v,w)$, as in the toggle pulse calculation. The cubic nullcline shifts, the recovery nullcline stays fixed, and the state initially remains at the old point. The new vector field determines subsequent firing or recovery. A parameter change therefore differs from the state kicks shown above.''')
    code('p4-dynamics-convergence',r'''# Independently tighten the neuronal integration and extend its retained window.
for I,baseline in fhn_solutions.items():
    tight=solve_ivp(lambda t,z:p4_fhn(t,z,{'I':I}),(0,1200),[-1,1],
        t_eval=np.linspace(1000,1200,4001),method='DOP853',rtol=1e-10,atol=1e-12)
    assert tight.success
    base_range=np.ptp(baseline.y[:,baseline.t>=800],axis=1)
    tight_range=np.ptp(tight.y,axis=1)
    if I==.5:
        assert min(tight_range)>1 and max(abs(tight_range-base_range))<.02
    else:
        assert max(tight_range)<1e-5 and max(base_range)<1e-5
for a,sol in rep_solutions.items():
    ranges=np.ptp(sol.y[:,sol.t>=1000],axis=1)
    assert max(ranges)<1e-4 if a<rep_H else min(ranges)>.1
print('Longer/tighter neuron dynamics and retained repressilator regimes: pass')''')
    code('p4-restore-figure-style',"plt.rcParams.update({'font.size':11})")
    return result


def fig(name,caption):
    return r'\centering\includegraphics[width=.95\textwidth,height=.63\textheight,keepaspectratio]{'+name+r'.pdf}\par\smallskip{\small '+caption+'}'

SLIDES=[
('Toggle: mutual repression can preserve expression memory',r'''\[\dot u=\frac{\alpha_1}{1+v^2}-u,\qquad\dot v=\frac{3}{1+u^2}-v.\]
The proteins repress each other's production. More $u$ lowers $v$, releasing $u$ from repression: effective positive feedback.\par\medskip
All states and time are dimensionless. P4 uses Hill exponents two and $\alpha_2=3$, an explicitly different parameter set from P2. This is a teaching reduction of a genetic toggle.\par\medskip
\textbf{Question:} can the same environment maintain two different expression states?'''),
('A nullcline balances one protein; an equilibrium balances both',r'''\[\dot u=0:\quad u=\frac{\alpha_1}{1+v^2},\qquad \dot v=0:\quad v=\frac3{1+u^2}.\]
An intersection must satisfy both equations. Validate the root residual before interpreting it.\par\medskip
At $\alpha_1=3$, the roots are approximately $(0.382,2.618)$, $(1.213,1.213)$ and $(2.618,0.382)$. Which attract? Location alone does not tell us.\par\medskip
A trajectory can cross a nullcline while the other protein continues changing.'''),
('Different starts reveal two attracting expression states',fig('p4-toggle-memory','Same parameters and solver. Solid/dashed time traces distinguish u/v. The middle cross is a saddle; black dots are attracting equilibria.')),
('The Jacobian explains local recovery and saddle instability',r'''\[J=\begin{pmatrix}-1&-2\alpha_1v/(1+v^2)^2\\-6u/(1+u^2)^2&-1\end{pmatrix}.\]
Negative eigenvalue real parts mean small disturbances recover. One positive and one negative eigenvalue identifies a saddle.\par\medskip
At symmetric parameters, $u=v$ is invariant and separates the two basins. It is not one of the nullclines. Away from symmetry the basin boundary must be recalculated.\par\medskip
Biologically, the saddle separates persistent expression choices; it is not a third stable fate.'''),
('Follow equilibria through both switching thresholds',fig('p4-toggle-hysteresis','Black curves are equilibrium branches, not trajectories. Coloured curves are finite-duration warm-start sweeps. Independent folds: alpha1 approximately 2.70079 and 3.54241.')),
('Hysteresis links parameter history to biological memory',r'''Inside the bistable interval, both expression states can attract. A fold removes one stable state together with the saddle.\par\medskip
An increasing production sweep follows one branch until that state is lost; the reverse sweep follows the other branch to a different threshold.\par\medskip
Finite sweeps can lag near a fold. Validate folds independently; a failed root correction is not evidence of a bifurcation. The notebook parameterizes the exact equilibrium curve and checks its turning points.'''),
('A parameter pulse changes the landscape, not the instantaneous state',fig('p4-toggle-pulses','Each segment starts at the previous final protein state. Returning production to 3 restores the old landscape, but the expression state can remain switched.')),
('From positive feedback memory to a negative feedback rhythm',r'''The repressilator rewires repression into a ring:\[p_1\dashv p_2\dashv p_3\dashv p_1.\]
\[\dot p_1=\frac\alpha{1+p_3^3}-p_1,\quad\dot p_2=\frac\alpha{1+p_1^3}-p_2,\quad\dot p_3=\frac\alpha{1+p_2^3}-p_3.\]
Production competes with loss; cyclic repression delays the response.\par\medskip
This dimensionless three-protein reduction omits explicit mRNA. It is not a fit to the original experimental repressilator.'''),
('Recurring expression requires persistent peaks in all three states',fig('p4-rep-traces','Matched initial state, solver and axes; retained window 1000--1040 from integrations to 1200. Read the sequence of protein peaks as well as their amplitude.')),
('Three-state dynamics require three-dimensional phase space',fig('p4-rep-space','Crosses locate symmetric equilibria. The right panel is a projection: separated p3 values can project onto the same p1,p2 coordinates.')),
('Derive the balance before interpreting a Hopf candidate',r'''At the symmetric equilibrium, $p_1=p_2=p_3=s$ and\[\alpha=s(1+s^3),\qquad k=\frac{3s^3}{1+s^3}.\]
The Jacobian eigenvalues are\[\lambda_0=-1-k,\qquad\lambda_\pm=-1+\frac k2\pm i\frac{\sqrt3k}{2}.\]
The real eigenvalue remains negative. The complex pair crosses at $k=2$, giving $\alpha=3\sqrt[3]2\approx3.77976$.\par\smallskip
The equilibrium still exists after losing attraction.'''),
('Hopf connects oscillatory instability to nonlinear rhythms',r'''A complex eigenvalue $\sigma+i\omega$ describes local growth/decay at rate $\sigma$ and rotation at frequency $\omega$.\par\medskip
A Hopf investigation checks a pair crossing $\sigma=0$, $\omega\ne0$, transversality and nonlinear nondegeneracy. Complex eigenvalues alone can simply describe damped oscillations.\par\medskip
Here the linear crossing has $\omega=\sqrt3$ and local period $2\pi/\sqrt3$. Nonlinear cycles need separate evidence; the crossing does not determine their amplitude or criticality.'''),
('Balance and periodic extrema answer different questions',fig('p4-rep-branches','Orange points are corrected periodic extrema, with closure and Floquet checks in the notebook. Samples do not establish the complete branch or its connection to onset.')),
('Interpret the biological rhythm with the right evidence',r'''Sequential peaks describe repeated release and repression, not steady co-expression.\par\medskip
An equilibrium branch locates balanced production and removal. Periodic extrema locate recurring high and low expression. Both use protein units; neither horizontal axis is time.\par\medskip
Peak spacing measures period only after settling. Near onset, slow growth or decay can fool short integrations. An uncalibrated dimensionless period is not an experimental time in seconds.'''),
('A different neuron model prepares the same analysis techniques',r'''\[\dot v=v-v^3/3-w+I,\qquad \dot w=0.08(v+0.7-0.8w).\]
$v$: fast voltage-like excitation; $w$: slow recovery; $I$: applied drive. All are dimensionless.\par\medskip
Fast excitation and delayed recovery compete. FitzHugh--Nagumo is a phenomenological example, distinct from the assessed Morris--Lecar and Prescott/Sejnowski models. It does not resolve specific ionic conductances.\par\medskip
Question: does one large excursion mean a neuron will keep firing?'''),
('Match neuronal time traces to their phase portraits',fig('p4-neuron-panels','Same model, starts, integration and axes. Low drive rests; intermediate drive repeatedly excites and recovers; high drive returns to an elevated balance.')),
('Unique equilibria can still lose stability',r'''\[w=v-v^3/3+I,\quad w=(v+0.7)/0.8.\]
The intersection satisfies $I=(v+0.7)/0.8-v+v^3/3$, with $dI/dv=0.25+v^2>0$: one equilibrium at each current.\par\medskip
\[J=\begin{pmatrix}1-v^{*2}&-1\\0.08&-0.064\end{pmatrix}.\]
Trace zero and positive determinant identify linear crossings near $I=0.33128,1.41872$. Nonlinear bifurcation type needs further analysis.'''),
('Excitability differs from repetitive firing',fig('p4-neuron-excitability','Left: equilibrium branches and orange finite-window v extrema at I=0,0.5,1.6; these are not continued cycles. Right: fixed I=0, small and larger state kicks. A large excursion returns to rest.')),
('A current step shifts the excitation nullcline',r'''Changing $I$ shifts $w=v-v^3/3+I$ while the recovery nullcline stays fixed. The state remains continuous at the change and then follows the new vector field.\par\medskip
Changing the state at fixed $I$ asks a different question: can this resting system respond strongly and recover?\par\medskip
These thresholds belong to this model and parameter set. Transfer the reasoning to another neuron model; do not transfer thresholds, ionic interpretations or excitability-class labels.'''),
]

SLIDE_SECTIONS = {0: 'P4.2 Toggle switch: memory and switching', 7: 'P4.3 Repressilator: rhythms and Hopf', 14: 'P4.4 FitzHugh–Nagumo: excitability'}

SLIDES.append(('A sustained current step recruits repetitive firing', fig('p4-neuron-current-step', 'States remain continuous at t=60 and t=260. Current changes the vector field; return to zero drive restores recovery towards rest.')))
