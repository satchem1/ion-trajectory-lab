"""Einfaches HF-Programm (D EHFP, 15.02.85), translated from BASIC to Python.

Trajectory of an ion in a planar RF 2N-pole field. Run it with
    python hf_program.py
to get an animated plot with sliders for N, ETA0, ST, start point, start
velocity and charge sign. Needs numpy and matplotlib.

Units are the original program's: lengths in units of the rod radius r0,
time in integration steps (ST steps per RF period), velocities in r0 per step.

Changes from the BASIC listing:
  * The force uses the complex power z**(N-1) instead of ATN(Y/X) with the
    SGN(X) correction. The SGN(X) trick is only correct for even N; for odd N
    (hexapole, 10-pole, ...) the original pushes ions the wrong way when X < 0.
  * A charge sign Q = +1 / -1 is added so negative ions can be simulated.
  * An ion that reaches r >= 1 (the rods) is stopped.
"""
import numpy as np


def trajectory(N=4, ETA0=0.4, ST=24, X=0.0, Y=0.2, VX=0.01, VY=0.0, Q=1, periods=400):
    """Return an (n, 2) array of positions, one per integration step."""
    # lines 40-70: force amplitude table for one RF period
    CA = 2 * np.pi / (ST * (N - 1)) * np.sin(np.pi / ST) * ETA0
    F = Q * CA * np.sin(2 * np.pi * np.arange(ST) / ST)

    z = complex(X, Y)
    v = complex(VX, VY)
    out = np.empty((periods * ST, 2))
    n = 0
    for _ in range(periods):              # line 180: GOTO 120
        for I in range(ST):               # line 120
            z += v                        # line 130
            out[n] = z.real, z.imag
            n += 1
            if abs(z) >= 1.0:             # ion hits a rod
                return out[:n]
            # lines 140-160: v -= F(I) * conj(z**(N-1)), i.e.
            # VX -= CB*cos((N-1)PHI), VY += CB*sin((N-1)PHI), CB = r**(N-1) F(I)
            v -= F[I] * (z ** (N - 1)).conjugate()
    return out


def main():
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation
    from matplotlib.widgets import Slider, RadioButtons

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_axes([0.05, 0.08, 0.55, 0.85])
    ax.set_aspect("equal")
    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.axhline(0, lw=0.5, color="0.7")
    ax.axvline(0, lw=0.5, color="0.7")
    ax.set_title("Einfaches HF-Programm")
    rods = []
    (line,) = ax.plot([], [], lw=0.8)
    (dot,) = ax.plot([], [], "o", ms=7)

    specs = [("N", 2, 10, 4, 1), ("ETA0", 0.0, 3.0, 0.4, 0.01), ("ST", 8, 100, 24, 1),
             ("X", -0.9, 0.9, 0.0, 0.01), ("Y", -0.9, 0.9, 0.2, 0.01),
             ("VX", -0.05, 0.05, 0.01, 0.001), ("VY", -0.05, 0.05, 0.0, 0.001),
             ("periods", 10, 2000, 400, 10)]
    sl = {}
    for i, (name, lo, hi, val, step) in enumerate(specs):
        sax = fig.add_axes([0.72, 0.88 - i * 0.07, 0.22, 0.03])
        sl[name] = Slider(sax, name, lo, hi, valinit=val, valstep=step)
    rax = fig.add_axes([0.72, 0.18, 0.15, 0.1])
    charge = RadioButtons(rax, ("positive", "negative"))

    state = {"xy": np.zeros((1, 2)), "k": 0}

    def recompute(_=None):
        p = {k: s.val for k, s in sl.items()}
        N, ST = int(p["N"]), int(p["ST"])
        state["xy"] = trajectory(N, p["ETA0"], ST, p["X"], p["Y"], p["VX"], p["VY"],
                                 1 if charge.value_selected == "positive" else -1,
                                 int(p["periods"]))
        state["k"] = 0
        for r in rods:
            r.remove()
        rods.clear()
        rr = min(0.3, 1.6 / (2 * N))
        for k in range(2 * N):
            a = k * np.pi / N
            c = plt.Circle(((1 + rr) * np.cos(a), (1 + rr) * np.sin(a)), rr,
                           color="tab:red" if k % 2 == 0 else "tab:blue", alpha=0.5)
            ax.add_patch(c)
            rods.append(c)
        col = "tab:orange" if charge.value_selected == "positive" else "tab:blue"
        line.set_color(col)
        dot.set_color(col)

    for s in sl.values():
        s.on_changed(recompute)
    charge.on_clicked(recompute)
    recompute()

    def update(_):
        xy = state["xy"]
        state["k"] = min(len(xy), state["k"] + 40)  # steps drawn per frame
        k = state["k"]
        line.set_data(xy[:k, 0], xy[:k, 1])
        dot.set_data([xy[k - 1, 0]], [xy[k - 1, 1]])
        return line, dot

    anim = FuncAnimation(fig, update, interval=30, blit=False, cache_frame_data=False)
    fig._anim = anim
    plt.show()


if __name__ == "__main__":
    main()
