# Sharp length bounds for two families of binary stabilizer codes of distance eight

MrBentheBuilder, Independent Researcher | 30 December 2026 | Preprint v1.0.0

[Read the paper](DistanceEight.pdf) | [GitHub](https://github.com/MrBentheBuilder/distance-eight-stabilizer-codes) | [Prior art and attribution](AUDIT.md)

In the nonzero evaluation model over a field of size 2^m, m at least eight, the maximum length is 2^m minus 32. At that length the minimum number of checks is 5m + 1. The eight-bit endpoint is 224. A separate affine model admits a sharp 232-site bound for proper subsets. The complete field also admits a 256-site code. Both theorems require the stated check-space hypotheses. No unrestricted optimality or priority is claimed.

Section 13 credits earlier constructions by Zeel Patel and Steven Joseph Johnson missed in the comparison accompanying the [previous preprint](https://doi.org/10.5281/zenodo.25809084). The November snapshot in that work is a dated comparison.

The paper, typesetting source, documentation and original data are licensed under [CC BY 4.0](LICENSE-DATA.md). Python, Rust and Lean code is licensed under [MIT](LICENSE-CODE.txt).

## Offline verification

Extract first. In this directory run a 64-bit Python 3.10+ interpreter without optimization. Full mode also requires Rust with a working linker and several GB of memory. No Python packages are needed.

    python -B replay.py

This checks SHA256SUMS, both models, all finite lemmas used in the paper, witness files, the earlier algebraic and random examples, and the current comparison arithmetic. It compiles trusted local checker source into temporary files. Allow several minutes. A complete run ends with COMBINED FULL PASS.

    python -B replay.py --quick
    python -B negative.py
    lean Support.lean

Quick mode omits twelve required random or cyclic lower bounds and the optional Rust cross-checks on algebraic examples. The replay includes both suites of negative tests. The standalone negative.py repeats ten mutations. Lean 4.24.0 with Std checks the support identity, conditional distance arguments and one numerical inequality. No complete Lean formalization is claimed.

## Directory map

* ref224 contains the field direction count, finite pairing enumeration and derivative tests. gap.py imports rigidity.py. All use integer arithmetic.
* strong contains one 40-check construction with the entire field and 39 further masks. In H files rows are X|Z, first site on the left, with zero-based logical labels. At length 256 the order is powers of the inverse of the byte 2 modulo hexadecimal 11d, starting at exponent zero, then zero. Restrictions retain that order. At 146 the mask is in the JSON. Otherwise see the .mask files.
* gaps/drop duplicates the strong 146 and 256 inputs for an independent field check. gaps/r42 uses byte order instead, with seven matrices. strict.py checks degree at most two, projections, field directions, commutation, rank and witnesses. binary.py independently checks all 47 directly from binary columns using pair and triple syndromes, checks the 39 masks against their parent and computes the puncture dimension at 256.
* latecheck gives a second 256-site code, from a cyclic parent. Its distance uses the full Rust test. See the generator, trace and invariant in verify.py.
* base contains the 95 additional matrices, power checks, syndrome certificates, the nonzero-model 224 construction and the Rust verifier. It includes some alternative matrices at the same length.
* Support.lean was checked with Lean 4.24.0. The main results use mathematical and computational proofs. Internal checks and AI-assisted reviews do not establish external peer review.

The 40-check and trace-mask constructions give different pure codes with the same parameters at length 256. The commutation mask dimensions are 102 and 75. See Section 11 for the exact equivalence group and Section 13 for the larger nonadditive comparison.
