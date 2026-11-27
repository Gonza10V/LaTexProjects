def selkov(t, state, params):
    x, y = state
    conversion = (params["a"] + x*x)*y
    return np.array([-x + conversion, params["b"] - conversion])
