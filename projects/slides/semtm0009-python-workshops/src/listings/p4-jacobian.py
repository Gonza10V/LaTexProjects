def jacobian(state,params):
    x,y = state
    q = params["a"]+x*x
    return np.array([[-1+2*x*y,q],[-2*x*y,-q]])
for b in b_values:
    params = {"a":0.1,"b":b}
    z = equilibrium(b)
    J = jacobian(z,params)
    J_numeric = numerical_jacobian(selkov,z,params)
    assert np.allclose(J,J_numeric,atol=1e-7)
    print(f"b={b}: eigenvalues={np.linalg.eigvals(J)}")
