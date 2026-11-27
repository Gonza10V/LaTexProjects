p = {"a": 0.1, "b": 0.6}
state = np.array([0.5, 1.0])
rate = selkov(0., state, p)
print("state", state, "rate", rate)
assert np.allclose(rate, [-0.15, 0.25])
