#!/usr/bin/env python3

import matplotlib.pyplot as plt
import scipy.integrate
import numpy as np


def fhn(t, x, par):
    epsilon = 0.08
    v, w = x
    v_dot = v - v**3 / 3 - w + par
    w_dot = epsilon * (v + 0.7 - 0.8 * w)
    return [v_dot, w_dot]


def plot_nullclines(func, par, xlo, xhi, nx, ylo, yhi, ny, ax=None):
    # Evaluate the ODE function at each point on a coordinate grid
    xx, yy = np.meshgrid(np.linspace(xlo, xhi, nx), np.linspace(ylo, yhi, ny))
    coords = np.c_[xx.ravel(), yy.ravel()]
    ode_rhs = np.array([func(0, coord, par) for coord in coords])

    # 2d arrays of v_dot and w_dot at each coordinate grid-point
    v_dot = ode_rhs[:, 0].reshape(xx.shape)
    w_dot = ode_rhs[:, 1].reshape(yy.shape)

    if not ax:
        _, ax = plt.subplots()

    ax.contour(
        xx, yy, v_dot, levels=0, colors="orange"
    )  # v nullcline: contour where v_dot = 0
    ax.contour(
        xx,
        yy,
        w_dot,
        levels=0,
    )  # w nullcline: contour where w_dot = 0

    return ax


def plot_trajectory(
    func, initial_cond, par, transient_time, sim_time, ax=None, **plot_kwargs
):
    # Integrate for a bit to get rid of transients
    soln = scipy.integrate.solve_ivp(
        lambda t, x: func(t, x, par),
        [-transient_time, 0],
        initial_cond,
    )
    # Integrate again from the previous state
    soln = scipy.integrate.solve_ivp(
        lambda t, x: func(t, x, par),
        [0, sim_time],
        soln.y[:, -1],
        atol=1e-9,
        rtol=1e-9,
    )

    if not ax:
        _, ax = plt.subplots()

    ax.plot(soln.y[0], soln.y[1], **plot_kwargs)

    return ax


def plot_flow_field(func, par, xlo, xhi, nx, ylo, yhi, ny, ax=None):
    # Evaluate the ODE function at each point on a coordinate grid
    xx, yy = np.meshgrid(np.linspace(xlo, xhi, nx), np.linspace(ylo, yhi, ny))
    coords = np.c_[xx.ravel(), yy.ravel()]
    ode_rhs = np.array([func(0, coord, par) for coord in coords])

    # 2d arrays of v_dot and w_dot at each coordinate grid-point
    v_dot = ode_rhs[:, 0].reshape(xx.shape)
    w_dot = ode_rhs[:, 1].reshape(yy.shape)

    if not ax:
        _, ax = plt.subplots()

    ax.quiver(xx, yy, v_dot, w_dot)

    return ax


def main():
    pars = [0, 1, 2]
    _, axarr = plt.subplots(1, len(pars), figsize=(8, 3.5), sharex=True, sharey=True)

    for ax, par in zip(axarr, pars):
        plot_nullclines(fhn, par, xlo=-2, xhi=2, nx=50, ylo=-2, yhi=4, ny=50, ax=ax)
        plot_flow_field(fhn, par, xlo=-2, xhi=2, nx=10, ylo=-2, yhi=4, ny=10, ax=ax)
        plot_trajectory(
            fhn,
            initial_cond=[0, 0],
            par=par,
            transient_time=50,
            sim_time=40,
            ax=ax,
            color="k",
        )
        ax.set_title(f"$I={par}$")
    axarr[1].set_xlabel("State $v$")
    axarr[0].set_ylabel("State $w$")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
