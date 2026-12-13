# Ion Trajectory Lab

An interactive, browser-based simulator of ion trajectories in electric (and optional magnetic) fields. It needs no installation: open `index.html`, or use the hosted version on GitHub Pages.

**Live app:** https://satchem1.github.io/ion-trajectory-lab/

## What it contains

The app has three tabs.

### 1. Lab
- Interactive 2D animation of positive and negative ions in several fields:
  - RF multipole (2N-pole)
  - Paul trap / quadrupole mass filter, with a live Mathieu stability diagram
  - uniform, AC and rotating fields
  - point charge and dipole
  - a custom formula
  - optional magnetic field B_z
- Optional ion–ion Coulomb interaction.
- Parameter-sweep experiments that rank combinations by storage stability, with a heatmap and CSV export.
- Plain-English explanations of the effects you see.
- The RF-multipole mode is a faithful translation of the 1985 BASIC program *Einfaches HF-Programm* (D EHFP, 15.02.85). The integrator is the same drift-kick scheme. The original's `SGN(X)` quadrant trick, which is only correct for even N, is replaced by the complex power z^(N−1).

### 2. Paper: 22-pole ion temperature (2009)
This tab re-implements the single-ion model with Langevin buffer-gas collisions from:

> O. Asvany and S. Schlemmer, *Numerical simulations of kinetic ion temperature in a cryogenic linear multipole trap*, Int. J. Mass Spectrom. **279**, 147–155 (2009). doi:10.1016/j.ijms.2008.10.022

It reruns Figs. 3, 4, 5, 6, 7a, 7b and 7e, plus results quoted in the text, in parallel Web Workers. The published values are plotted alongside.

How close it gets:
- **Matches:** Fig. 5 and the size of the ion cloud.
- **Within about 1–2 K:** temperatures in the 8-, 22- and 32-pole traps.
- **10–25% hotter than published:** low-order traps and the strong-heating cases.
- **Not reproduced:** Figs. 7c, 7d, 7f and 8. They need a self-consistent space-charge solver or numerically solved 3D electrode fields.

Values marked "≈" were read off the published figures by eye.

### 3. Tandem mass spectrometer (2010)
This tab follows each ion in 3D through a quadrupole mass filter, a cryogenic 22-pole trap with He buffer gas, and an analysing quadrupole. It is modelled on:

> A. Svendsen, U. J. Lorenz, O. V. Boyarkin and T. R. Rizzo, *A new tandem mass spectrometer for photofragment spectroscopy of cold, gas-phase molecular ions*, Rev. Sci. Instrum. **81**, 073107 (2010). doi:10.1063/1.3458014

- **Reproduces:** the source spectrum (Fig. 4) and the trapped-ion spectra with the laser off and on (Fig. 6).
- **Shows:** an animation of the ion cloud through the instrument under different conditions.
- **Inputs:** each one is labelled as taken from the paper or assumed where the paper is silent. The assumed ones are the quadrupole dimensions, the ion energies, the 22-pole RF amplitude, the He density, the electrode voltages, and the He-attachment and photofragment yields.
- **Idealised:** ideal multipole fields, with no quadrupole fringe fields. The octupole guide and the benders are treated as lossless.

## Python
`hf_program.py` is a line-by-line translation of the 1985 BASIC listing, with matplotlib sliders:

```
pip install numpy matplotlib
python hf_program.py
```

## Units and conventions
- **Lab tab:** dimensionless. Lengths are in electrode radii r₀, time in RF periods T, and velocities in r₀/T.
- **Paper and tandem tabs:** SI units throughout, with masses in u and energies in eV.

## Licence
MIT, see `LICENSE`. The papers cited above are not included in this repository; please cite them directly.
