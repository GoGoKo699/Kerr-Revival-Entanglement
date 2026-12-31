# Entanglement survives a blurred Kerr revival

**Can a split light pulse still yield all its entanglement when its overlap with the ideal cat state tends to zero?**

Yes. At a rational Kerr revival with q branches, a bright pulse supplies log₂ q ebits minus the uncertainty about which branch is first after learning the orientation. The remaining uncertainty is a classical conditional entropy of a wrapped Gaussian.

With two branches, mean photon number N and Gaussian pulse width 1/(2N), the limiting yield is about 0.585 ebits. For widths between N to the powers −3/2 and −1, the yield tends to one ebit while the fixed-state fidelity vanishes.

Take the many-copy distillation rate first, then the bright limit at fixed q. Jitter is independent from shot to shot. The model includes a common phase convention and a balanced splitter without photon loss.

## [One more branch in a Kerr revival](science/ternary-revivals.md)

For a hidden phase with independent fair ternary digits 0 and 2, raising the branch count from 3ʳ to 3ʳ + 1 gains r/2 + O(1) distillable ebits per shot at mean photon number q⁴. The [joint analysis](science/ternary-revivals.md) connects this model with [Bosonic-Phase-Noise-Capacity](https://github.com/GoGoKo699/Bosonic-Phase-Noise-Capacity).

## Read and check

Start with [the physical model and theorem](science/model.md) or go directly to [the proof](science/result.md). The [source comparison](references/README.md) identifies the inherited tools. For a guided route, use [the learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run `python3 verify.py` from this directory. The checks verify the cyclic phase coefficients, the spectrum of the label mixture and numerical values of the limiting rate. See [requirements and expected output](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
