def equilibrium(b, a=0.1):
    return np.array([b,b/(a+b*b)])
root_result = root(lambda z: selkov(0.,z,p), [0.7,1.2])
eq = equilibrium(p["b"],p["a"])
residual = np.linalg.norm(selkov(0.,root_result.x,p),np.inf)
assert root_result.success and residual < 1e-9
assert np.allclose(root_result.x,eq,atol=1e-8)
print("Analytical / numerical:",eq,root_result.x,"residual:",residual)
