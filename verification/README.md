# Reproduce the finite checks

From the project root, with Python 3.10 or newer and NumPy installed, run

```sh
python3 verify.py
```

The checks verify the cyclic phase coefficients, the spectrum of the label mixture and numerical values of the limiting rate. All coprime phase numerators up to twice the denominator are tested for q from 2 through 11. Errors in Fourier identities must be below 10⁻¹⁰. The printed quadrature estimates use 2,048 midpoints and 25 wrapped images for widths 0.25, 0.5, 1, 2 and 4. They illustrate the limiting curve.

The last line begins with `PASS`. Run without the Python optimization flag so assertions remain active. The [analytic proof](../science/result.md) supplies the general claim.

[Source](../verify.py) · [Overview](../README.md)
