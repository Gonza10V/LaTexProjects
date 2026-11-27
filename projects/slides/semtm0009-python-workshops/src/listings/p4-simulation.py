def integrate(b, a=0.1, initial=(0.5, 1.0), end=600.,
              rtol=1e-8, atol=1e-10):
    params = {"a": a, "b": b}
    times = np.linspace(0., end, round(end/0.05) + 1)
    sol = solve_ivp(lambda t,z: selkov(t,z,params), (0.,end), initial,
        t_eval=times, method="LSODA", rtol=rtol, atol=atol)
    if not sol.success or not np.all(np.isfinite(sol.y)):
        raise RuntimeError(sol.message)
    return sol
b_values = [0.3, 0.6, 0.9]
solutions = {b: integrate(b) for b in b_values}
