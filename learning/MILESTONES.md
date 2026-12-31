# 30 milestones

Twelve background steps connect coherent light with entanglement rates. The remaining eighteen follow the averaged pulse through local processing and a matching rate bound.

Within each phase, the preceding step supplies the starting point for the next question. The second phase uses the whole first phase. Each target identifies the inference to carry forward.

## Background and preliminaries

Use [Watrous, chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf), the [worked bridge](BRIDGE.md) and the [model](../science/model.md).

**M01 · What is a coherent pulse?** Read its amplitudes from a Poisson law and a linear phase.

**M02 · How does a Kerr pulse differ from propagation?** Compare number-squared and number-linear phases.

**M03 · Where does a fractional revival occur?** Identify the cyclic or anticyclic sequence at a rational phase.

**M04 · What does a balanced splitter do?** Track a coherent input and vacuum into two equal amplitudes.

**M05 · Why can a split cat be entangled?** Apply linearity to the branches while keeping their relative phases.

**M06 · Which pulse errors are hidden?** Separate independent jitter from a fixed unknown parameter common to all shots.

**M07 · What does fixed-state fidelity measure?** Average the overlap with the noise-free target over two independent counts.

**M08 · Why consider ebits?** Compare recovery of one target vector with distillation from many resource states.

**M09 · How can a classical label change the answer?** Compute the entropy of two orthogonal Bell phases at unequal weights.

**M10 · What is a separable comparison?** Delete the coherence between matching labels to obtain a mixture of product states.

**M11 · What can hashing recover?** Relate the coherent information of a finite labeled mixture to a one-way rate.

**M12 · Which limit comes first?** State the many-copy task at fixed intensity before taking the bright limit.

## Mechanism and result

Follow [the proof](../science/result.md) in the order below. Use [the finite checks](../verification/README.md) to test examples and [the source comparison](../references/README.md) to place the contribution.

**M13 · When is a pure-vector expansion enough?** Use the fourth Poisson moment to bound the residual quadratic phase and locate its breakdown.

**M14 · What replaces that approximation?** Average first and write the two damping kernels in the number basis.

**M15 · How are offsets controlled?** Sum Poisson deviations and Gaussian decay after truncating the tails.

**M16 · Which phase correction enforces periodicity?** Remove the known half-cell shift for odd products of numerator and denominator.

**M17 · Why are the branch amplitudes equal?** Fourier transform the vanishing cyclic autocorrelation of the chirp.

**M18 · Why are the aliases orthogonal?** Use unit modulus of the original sequence to compare shifts of its Fourier vector.

**M19 · How does orientation reduce the uncertainty?** Define the residual angle and the posterior cyclic label.

**M20 · How accurate is a discrete alphabet?** Use coherent overlaps and the positive Gram square root to orthogonalize each local family.

**M21 · What controls the rate from above?** Compare each conditional mixture with the matching separable diagonal.

**M22 · Why can an optical tail be ignored?** Pinch local cutoffs and bound the weighted entropy of rare sectors.

**M23 · How does the trace error affect this bound?** Combine the finite local dimension and the continuity estimate for relative entropy of entanglement.

**M24 · What can each party separate locally?** Split number into quotient and remainder without measuring either.

**M25 · Why does this preserve the branch?** Compare nearby Poisson amplitudes and identify the common quotient factor.

**M26 · How is orientation inferred?** Use the adjacent quotient amplitudes to control the circular measurement error.

**M27 · What must be communicated?** Have Alice send her orientation estimate and correct the label bases at both ends.

**M28 · How is the predicted rate attained?** Hash separately within a fixed finite set of orientation bins.

**M29 · What happens at a wrap boundary?** Distinguish bounded angular densities from concentration at the center.

**M30 · Which scale actually destroys usable entanglement?** Combine the alias entropy and the fixed-state overlap in all three brightness regimes.

[Return to the question](../README.md)

## Applying the final milestone to [one more branch in a kerr revival](../science/ternary-revivals.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) (Cambridge, 2018) for entropy, relative entropy and the cost of compressing a distribution. Split the Kerr phase into local and crossing terms. Use the Poisson residue of one output to find the entropy of the other. Compare your calculation with the [finite check](../verification/check_ternary_revivals.py).
