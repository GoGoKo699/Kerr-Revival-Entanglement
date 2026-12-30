# Which information does the random pulse erase?

We reduce the [physical model](model.md) to a classical uncertainty within a finite entangled state. There are two traps. Linearizing a random Kerr phase shot by shot is inaccurate at the transition. Trace distance alone also does not control entanglement in an infinite-dimensional space.

## The averaged replacement

Let $\rho$ be the actual two-arm state and $\rho'$ the one with $\exp(-i\xi\hat n^2)$ replaced by the linear rotation $\exp(-2i N\xi\hat n)$. In trace norm,

```math
 \|\rho-\rho'\|_1=O(N^{-1/4})
```

uniformly in $\sigma_N$. For $c=N\sigma_N\le N^{-1/4}$, remove a scalar phase. The pure-vector error is at most $|\xi|\sqrt{\mathbb E(J-N)^4}$ for $J\sim\mathrm{Pois}(N)$. Its expectation is $O(c)$ since the fourth central moment is $3N^2+N$.

For larger c work **after averaging**. Truncate both inputs to counts between $N/2$ and $3N/2$. The omitted trace norm is exponentially small by the Poisson tail and the gentle projection inequality. On offset $d=j-l$ of their number matrices the respective damping factors are

```math
 e^{-c^2 d^2(j+l)^2/(2N^2)},\qquad e^{-2c^2 d^2}.
```

Their difference in absolute value is at most

```math
 C (cd)^2 e^{-(cd)^2/2}
 \frac{|j-N|+|l-N|}{N}.
```

The entry also has the factor $\sqrt{\Pr(J=j)\Pr(J=l)}$. Cauchy–Schwarz bounds the weighted sum of the deviations on each offset by $2\sqrt N$. Each matrix unit has trace norm one. Summing over offsets gives $O(1/(c\sqrt N))$ by the Gaussian sum, as required. Splitting the light is an isometry.

## A q-point coherent constellation

Write $u_m=\exp(-i\pi a m^2/q)$. If aq is odd, remove the linear phase $\exp(i\pi m/q)$ to make the sequence q-periodic. Otherwise leave it alone. The removed rotation is known and common. Denote the resulting periodic sequence by v. Its cyclic autocorrelation at offset d is zero unless d is a multiple of q, since the ratio $v_{m+d}/v_m$ is a constant times $\exp(-2\pi i a d m/q)$.

Write $v_m=\sum_{l=0}^{q-1} b_l e^{2\pi i l m/q}$. Autocorrelation gives $|b_l|=1/\sqrt q$. The cyclic shifts of b are orthonormal since the Fourier values v have unit modulus. After compensating the known rotation and choosing splitter phases, the component of $\rho'$ at angle $\theta$ is

```math
 |\Psi_\theta\rangle=\sum_l b_l
 |\beta e^{i(\theta+2\pi l/q)}\rangle_A
 |\beta e^{i(\theta+2\pi l/q)}\rangle_B,
 \qquad \beta=\sqrt{N/2}.
```

At fixed t the q possible angles give cyclic shifts of the coefficient vector on exactly the same local coherent alphabet.

## Upper bound without a continuity assumption on distillation

Use relative entropy of entanglement $E_R$, the infimum of relative entropy to separable states. It bounds distillable entanglement by monotonicity, subadditivity and the overlap test against a maximally entangled target. In detail, a separable state passes the rank-D target projector with probability at most $1/D$, so passing with probability $1-\epsilon$ costs at least $(1-\epsilon)\log_2 D-h_2(\epsilon)$ bits of relative entropy.

For $\rho'$ first condition on t. A local q-point alphabet has Gram matrix $I+O(e^{-\kappa_q N})$ in operator norm by the coherent-state overlap. Its polar orthogonalization changes each vector by that order. The conditional state is supported on local dimension q and is exponentially close to a mixture of orthogonal states $\sum_l b_{l-k}|ll\rangle$ with posterior weights for K. In this ideal basis the separable comparison $\sum_l |ll\rangle\langle ll|/q$ gives relative entropy $\log_2 q-H(K\mid T=t)$. Finite-dimensional continuity and convexity under mixing thus give the desired upper bound for $\rho'$. For the continuous mixture one may integrate the corresponding separable comparisons and use joint convexity, with arbitrarily small full-rank smoothing within each q-dimensional alphabet.

Here is the continuity step needed for the actual output. Pinch each local photon number into the two ranges at most $2N$ and above, with rounded cutoff. The bad probability is exponentially small since both states have Poisson marginals in the number basis of mean $N/2$. For either state the difference between $E_R$ and the probability-weighted sum over the four normalized blocks is between zero and the Shannon entropy of their labels. The lower bound is monotonicity for local projections with flags. For the upper bound use a block-diagonal separable comparison with matching probabilities. The extra term is the entropy gain of pinching, at most the label entropy. A block of probability p contributes at most $p\,g(N/p)$, using the thermal maximum-entropy function $g(x)=(1+x)\log_2(1+x)-x\log_2 x$ and the marginal entropy bound. All tail contributions vanish.

On the main block the normalized states are $O(N^{-1/4})$ apart in local dimension $O(N)$. For clarity, in local dimension d and at trace distance t the change in $E_R$ is bounded by

```math
 t\log_2 d+(1+t)h_2(t/(1+t)).
```

Mix each state with the appropriate normalized opposite part of their difference to produce the same state, adding weight $t/(1+t)$. Convexity and the reverse mixture bound with a cost of binary entropy give the estimate. The reverse bound follows by expanding relative entropy against a common separable comparison and bounding the Holevo information of the binary mixture. This proves $E_R(\rho)\le \log_2 q-H(K\mid T)+o(1)$ without using continuity of $E_D$.

## Local recovery of the orientation

Each party splits the local number coherently as $|qj+r\rangle\mapsto|j\rangle|r\rangle$. For a coherent state with argument x and mean $M=N/2$ this yields, uniformly in x, a product up to vanishing vector error,

```math
 \left(\sum_{j\ge0} c_j e^{iqjx}|j\rangle\right)
 \otimes \frac1{\sqrt q}\sum_{r=0}^{q-1} e^{irx}|r\rangle,
 \qquad c_j^2=\sum_{r=0}^{q-1}\Pr(\mathrm{Pois}(M)=qj+r).
```

Indeed adjacent Poisson probabilities have ratio $M/(m+1)$ tending uniformly to one in a window of width $M^{2/3}$, with negligible tails. The quotient register is identical for all q branches. The remainder states for the q points form an orthonormal Fourier basis.

Alice makes a canonical phase measurement on the quotient only. Its first circular moment relative to qx is $\sum_j c_j c_{j+1}\to1$ by the same ratio estimate. It thus estimates the orientation t consistently modulo $2\pi/q$. Alice sends the estimate to Bob. Each rotates the remainder by the negative estimate and changes from the Fourier basis to the label basis. Away from the chosen endpoint of the fundamental interval, the resulting state tends to $\sum_l b_{l-k}|ll\rangle$. The endpoint discontinuity is harmless. For a positive finite limiting width or an infinite limiting width, shrinking neighborhoods have vanishing mass by bounded density. For vanishing width, T concentrates at the center.

First keep a fixed finite binning of the estimate with no boundary at zero. For each bin, discard the residual orientation record. The finite-dimensional states converge to mixtures with the bin-averaged posterior. The same convergence holds for the true pulse by contractivity of the first replacement. An infinite quotient can if desired be truncated with a failure flag at a negligible Poisson tail before implementing the phase measurement.

Apply one-way hashing within each bin. The local entropy is $\log_2 q$ and the joint entropy is the bin-conditional alias entropy in the limit. Finite-dimensional entropy continuity handles the approximation. Refine the bins after taking the limit. The discrete conditional entropy converges to $H(K\mid T)$ by continuity of the posterior for positive finite width, while the two endpoint laws have deterministic or uniform aliases. Every sequence of widths has a subsequence converging in the extended nonnegative line, so the asserted vanishing difference holds for arbitrary width sequences.

[Return to the physical question](../README.md)
