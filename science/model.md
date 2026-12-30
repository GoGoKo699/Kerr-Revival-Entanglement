# Pulse noise at a fractional revival

Send a coherent state of amplitude $\sqrt N$ through a self-Kerr pulse. Its random unitary is

```math
 U=\exp[-i(\pi a/q+\xi)\hat n^2],\qquad
 \xi\sim\mathcal N(0,\sigma_N^2).
```

Here a and q are fixed coprime integers with $q\ge2$, and $\hat n$ is photon number. Mix the state with vacuum on a balanced beam splitter. Each party gets one arm and can use the common phase convention. The errors are independent between shots, hidden from both parties. There is no photon loss. Let $E_D$ denote the asymptotic distillable ebits per shot under local operations and classical communication. Take the many-copy rate at each N **before** increasing brightness.

## How much entanglement remains?

Let $\Theta=-2N\xi\bmod 2\pi$, with the representative centered at zero. Write $\Theta=T+2\pi K/q$ modulo one full turn, with $T\in[-\pi/q,\pi/q)$ and K in the q-element cyclic group. T is the orientation of the entire equally spaced constellation. K says which point is its origin.

For every nonnegative sequence of timing widths,

```math
 E_D=\log_2 q-H(K\mid T)+o(1)\qquad(N\to\infty).
```

The conditional entropy averages the ordinary discrete entropy of the q posterior probabilities. For $s=2N\sigma_N\gt0$, let w be the wrapped normal density of width s. At a given t the probabilities are proportional to $w(t+2\pi k/q)$ and the density of T is their unnormalized sum. At zero width the conditional entropy is zero. A one-way protocol attains the limit even against a two-way converse.

| Pulse width | Limiting entanglement |
|---|---|
| $N\sigma_N\to0$ | All $\log_2 q$ ebits |
| $N\sigma_N\to c$ with c positive and finite | The alias formula with wrapped width 2c |
| $N\sigma_N\to\infty$ | Zero |

At q = 2, two possible points separated by a half-turn compete for each orientation. Learning the orientation without learning the point is the key local operation. A measurement that identifies the point destroys the coherence being distilled.

The overlap with a fixed ideal state is much more fragile. If $N^{3/2}\sigma_N\to\infty$ it vanishes, even when $N\sigma_N\to0$. Its exact expression is the expectation of $\exp[-\sigma_N^2(J^2-L^2)^2/2]$ for independent Poisson counts J and L of mean N. The normalized difference $(J^2-L^2)/N^{3/2}$ converges to a continuous centered Gaussian by the central limit theorem. Splitting off a small interval around zero proves the claim.

[Proof of the rate](result.md) · [Earlier cat-state results](../references/README.md)
