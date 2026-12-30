# Literature and comparison audit

30 December 2026. This is a numerical screen of binary stabilizer codes with distance at least eight. It cannot certify absence of earlier work. The comparison columns are neither upper bounds nor a peer-reviewed list of records.

## Correct attribution

Zeel Patel's working note dated 13 December gives the seven parameter sets in the original preprint and both initial second-round targets. GitHub records creation at 2026-12-12 22:48 UTC. The earlier round checked all nine matrices. The pinned revision follows. See base/target147 for the separate checks.
https://gist.github.com/Kapersky1337/7019c76cf7cbe199646edfe8afd482f6/4f4e7018ce74b3a7b1c453e318af85996de9a77e

Steven Joseph Johnson's repository was created on 29 December at 10:59 UTC. His rank-40 matrices at the original seven lengths improve k by one at 146 and by two at the other six. I also checked 143, 145, 147, 171 and 255. The twelve files matched their manifest SHA-256 values. Their zero-based weight-eight witnesses commute outside the row space. Twelve exact Rust runs passed, recorded in verifyJ.log. To replay this separate check, save the raw URLs in johnson.json under the names Johnson143, Johnson145, etc. in a scratch directory, then run python -B check_external.py DIRECTORY. Third-party matrices are excluded from this archive.
https://github.com/stevej52/possibly-new-qubit-stabilizer-codes/blob/33308b1c9ac307da85959e26bffdacc83adb4a99/codes.csv

The 2019 classical table gives the cyclic parent, with different sites shortened. Its contiguous shortening does not meet the required Hermitian condition in this representation. The quantum argument in Section 11 includes independent verification of distance. The nonadditive 256-site comparison in Grassl and Roetteler, arXiv 0801.2150 p. 5, is essential for interpreting the dimension.

## Numerical inputs and gaps

base/screen.json retains the Grassl November snapshot, live frontier extracts, Girard, Demin, Patel, selected QEC Challenge entries and other comparisons documented in base/inputs.log and the references. extract.json adds numerical triples from Johnson's repositories including the code map and existence table, Stapleton's 162-row file, Li's 201 records, Turgut's 195 entries and the earlier seven. For a row with several candidate columns take the largest listed d among the named columns. This is intentionally generous. No predicted search target is treated as a construction. source-pins.json stores selected response hashes and URLs. A response hash pins the retrieved bytes, not their interpretation.

compare.py grants each input d minus 8 punctures with a unit dimension increase per puncture, even where purity is uncertain, then takes maxima including lengthening and direct sums. This convention is deliberately conservative for those rules. It is not a full closure under alternative constructions. For example, no general distance-preserving shortening assumption is made. The explicit column is the maximum across supplied matrices at that exact length. The lengthening column permits fixed sites and does not imply purity. The explicit difference compares only to the screen. Counts are lengths, never a count of independent discoveries.

Additional discovery work included arXiv, DataCite, GitHub repositories and gists, table queries, QEC Challenge, QArena, Quantavane and selected VerifyHash material. It did not exhaust unindexed files, forums, recent unpublished work, every method of propagation or every registry. The two restricted converses were not located in the material checked. The underlying enlargement, puncture spaces, cyclic parent, BCH and Boolean degree methods all have precedent. Consult the linked references in the manuscript before making any comparisons.
