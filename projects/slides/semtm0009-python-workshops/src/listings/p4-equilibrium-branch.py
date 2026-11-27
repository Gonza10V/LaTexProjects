branch = continue_equilibrium(selkov,equilibrium(.2),"b",{"a":.1,"b":.2},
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
fig.tight_layout(); render_figure(fig,"p4-equilibrium-branch")
