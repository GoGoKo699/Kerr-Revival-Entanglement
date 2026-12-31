# One more Kerr branch recovers half a bit per ternary scale

A coherent pulse with mean photon number $`q^4`$ undergoes the Kerr phase $`\exp(-i\pi \hat n^2/q)`$ and an independent hidden rotation of $`X`$ turns, then splits equally with vacuum. The rotations are fresh on each shot. Assume a shared phase convention, no loss and unrestricted local operations and classical communication. Take the many-copy distillation rate $`D_q`$ at fixed integer $`q\ge 2`$ before increasing $`q`$.

If $`X`$ has independent fair ternary digits 0 and 2, the two yields in ebits per shot are

```math
D_{3^r}=r(\log_2 3-1)+O(1),\qquad
D_{3^r+1}=r(\log_2 3-1/2)+O(1).
```

Thus **the gain is $`r/2+O(1)`$**. The brightness ratio tends to one. The effect comes from how the rotation wraps around the constellation.

## A formula uniform over phase laws

Write $`H_m(Y)=H(\lfloor m\{Y\}\rfloor)`$ in bits, with braces denoting fractional part. For every Borel rotation law, even if it changes with $`q`$,

```math
D_q=\log_2 q+H_q(qX)-H_{q^2}(X)+O(1).
```

The constant is absolute. The expression before the error is the deficit from uniformity of the first q-way bin, conditional on the second q-way digit.

**Optical resolution.** Let $`C_a(Y)`$ mix coherent states of amplitude $`ae^{2\pi iY}`$. If $`m/\sqrt2\le a\le m`$, then $`S(C_a(Y))=H_m(Y)+O(1)`$. Given the bin, displace its midpoint to vacuum. The remaining mean photon number is at most $`\pi^2`$, so each conditional entropy is bounded by the thermal entropy at that energy. The mixture entropy bound gives the upper estimate. Conversely, heterodyne detection gives $`ae^{2\pi iY}+Z`$ with circular Gaussian noise of unit second moment. The shortest circular error in turns is at most $`C|Z|/a`$ by chord geometry (use the trivial half-turn bound for $`|Z|\ge a/2`$). The signed modular bin error has bounded second moment, hence bounded entropy by comparison with a discrete Gaussian. The true bin is determined by this error and the observed bin. Holevo's bound gives the lower estimate. This argument uses the Poisson **width**, including when the law is singular.

**Converse.** Set $`m=q^2`$. The joint state $`\rho`$ has entropy $`S(C_m(X))`$ by unitary invariance. Twirl both arms together through $`J/q`$ turns for uniform $`J=0,\ldots,q-1`$, independent of $`X`$. This pinches total photon number modulo $`q`$. For number indices differing by a multiple of $`q`$, the Kerr phase ratio equals the ratio for a fixed linear phase. Indeed $`e^{-i\pi j^2/q}`$ is periodic up to the factor $`(-1)^q`$ per period. Thus the pinched state $`\sigma`$ is, up to a known rotation, the split version of $`C_m(X+J/q)`$. It is separable. Relative entropy to this comparison bounds distillation from above by

```math
S(\sigma)-S(\rho)=H_m(X+J/q)-H_m(X)+O(1).
```

The equality of relative entropy with the entropy gain follows by pinching. For the bound on rates apply data processing on many copies to the distillation protocol and test its output against the target of Schmidt rank $`K`$. A separable state passes with probability at most $`1/K`$, so a protocol of error $`e`$ costs at least $`(1-e)\log_2 K-h_2(e)`$ bits. Uniform translation randomizes the first q-way digit while preserving the second, giving $`H_m(X+J/q)=\log_2 q+H_q(qX)`$.

**Achievability.** In the split number basis the Kerr phase on total number $`j+k`$ factors into two local Kerr phases and $`e^{-2\pi i jk/q}`$. Trace out the first arm. After undoing the local Kerr phase, Bob has $`C_{m/\sqrt2}(X-P/q)`$ where $`P`$ is independent Poisson of mean $`q^4/2`$. Each nonconstant Fourier coefficient of its residue law has modulus

```math
\exp[-q^4\sin^2(\pi l/q)]\le e^{-4q^2},\qquad 1\le l\le q-1.
```

The residue law is within $`q e^{-4q^2}`$ in total variation of uniform by Fourier inversion. This also bounds the distance of the two m-bin laws. Classical entropy continuity on m letters costs $`o(1)`$ bits. Hence $`S(\rho_B)=H_m(X+J/q)+O(1)`$ by optical resolution. One-way hashing achieves $`S(\rho_B)-S(\rho)`$, up to arbitrary approximation. To use finite-dimensional hashing, locally replace numbers above a cutoff by a flag before coding. For fixed $`q`$ the entropies converge. Pinching into the cutoff blocks changes entropy by at most their label entropy, and blocks of total tail probability $`u`$ contribute at most $`2u g(q^4/u)`$ by subadditivity and concavity, where $`g`$ is the single-mode thermal entropy. Both costs vanish, and replacing either tail by a flag has the same vanishing bound.

## Counting ternary digits

Put $`n=3^r`$. At $`q=n`$ the unfolded entropy is $`2r`$ and the folded entropy is $`r`$, directly by shifting digits. Changing either bin count from $`n`$ to $`n+1`$ or from $`n^2`$ to $`(n+1)^2`$ costs $`O(1)`$ for any fixed law since every bin intersects only boundedly many bins of the other grid.

For the changed **law**, write $`X=2A/n+2B/n^2+Z/n^2`$ with independent r-digit ternary words $`A,B`$ using digits 0 and 1, and $`0\le Z\le1`$. The n-bin index of $`(n+1)X`$ equals $`2(A+B)`$ modulo $`n`$ plus a bounded integer error modulo $`n`$. Indeed the extra term before flooring is $`2B/n+(1+1/n)Z`$. Each index determines the other given the error. Two is invertible modulo $`n`$ and $`A+B`$ has no carries. Its independent digits have probabilities $`(1/4,1/2,1/4)`$, giving $`3r/2`$ bits. Substitution proves the two rates.

The [Kerr splitter construction](https://arxiv.org/abs/quant-ph/0302086) supplies the source and [Devetak–Winter hashing](https://arxiv.org/abs/quant-ph/0306078) the lower bound. The calculation here treats a random linear phase with growing branch count. Gaussian timing jitter and optimization over channel inputs are separate problems.

## Reproducing the example

Run `python3 verification/check_ternary_revivals.py` from the repository root. The [check](../verification/check_ternary_revivals.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Kerr-Revival-Entanglement/tree/f61fa257dd9c98fde11a8d178beb7fd07029b94a/science) and the [second model](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity/tree/90b1a1c8a4c5cef5940f7d7841cefaa3114196c3/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
