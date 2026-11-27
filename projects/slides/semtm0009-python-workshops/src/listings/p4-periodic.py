# Interpolated maxima give a full-cycle seed, rather than rounded output times.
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
print(np.column_stack([cycle_b,cycle_T,cycle_ok,cycle_stable]))
