# The critical exponents of k-primitive sets

[PaperAudit.lean](PaperAudit.lean) collects the four numbered results in manuscript order. The [coverage report](REPORT.md) explains the hypotheses and the [axiom reports](paper-audit.txt) list the dependencies. The declarations below belong to the KPrim namespace unless otherwise indicated.

| File | Declaration | Claim |
|---|---|---|
| KFinal.lean | k_primitive_endpoint | The finite inequality (1.2), with each supporting prime counted once |
| KCutoff.lean | all_exponents | The finite support inequality at every larger real exponent |
| KStatement.lean | real_cutoff, strong_cutoff | Inequality (1.1) for every real cutoff x at least 2 and exponent at least 1/k |
| KStatement.lean | packing | The intersection bound in Section 6 implies strong primitivity |
| KEqual.lean | endpoint_equality | Equality holds exactly for sets consisting entirely of primes |
| KGrid.lean | grid | Construction of a strongly primitive family from indexed primes |
| KLower.lean | supply, local_bound, sharp | Prime supply, reduction to supporting primes, and the sharp lower bound |
| KLower.lean | ordinary_iff, strong_iff | Both equivalences for every real exponent |
| KLower.lean | critical_exponents | The ordinary and strong infima are each 1/k |
| TwoPrimitive.lean | TwoPrimitive.two_primitive_inverse_sqrt | The endpoint and the equality characterization for k = 2 |

The predicate Primitive uses a finite set of other members. Strong uses a multiset, which permits repetitions. In both definitions the empty product is harmless because every member exceeds one. The lemma mem_through identifies the finite set used in the sums with the members at most x.

The definitions tau and tauStrong take the infimum over all real exponents for which the prime comparison holds for every admissible set and all real cutoffs at least 2. The proof first identifies each set of exponents with the closed ray starting at 1/k. This also proves attainment of the infimum.

## Reproduction

Use elan, Git and Python 3. Run the following commands in this directory. The initial download requires several GB.

```sh
lake update
lake exe cache get
lake env python3 check_paper.py
```

The toolchain is Lean 4.34.1. The mathlib revision is d13f23b723b8a846827a245b89c10fc7d3f11612. If the same toolchain and prebuilt libraries are already on PATH and LEAN_PATH, run `python3 check_paper.py` directly.

The script checks the small-prime table with rational arithmetic, compiles all seventeen modules (including PaperAudit) in a temporary directory with warnings treated as errors, and runs leanchecker on the results. It prints the source hashes, main statements and their axioms. The expected axioms are propext, Classical.choice and Quot.sound. Kernel replay uses the same Lean kernel. Run python3 check_constants.py to check the numerical table alone.

To inspect the [saved log](verification.txt) without rebuilding, run `python3 check_paper.py --log verification.txt`. This checks the source hashes against the [v1.0.0 record](verification-v1.0.0.txt), confirms that all 17 modules appear in the replay log and checks the axiom reports.

## Correspondence with the paper

* KPay and KRemove implement the removal step. The code cancels the full gcd with the retired owner for each affected member. This removes at least the prime power needed in Section 2. It uses a stepwise weighted arithmetic-geometric mean estimate.
* KBins and KLabel implement the balanced groups and distinct witnesses of Section 3.
* KSupport, KSmall and KGrowth prove the bound used for Section 4. The code handles the small primes by enumerating the 15 possible nonempty supports through 7.
* KTerminal sums the remaining weights. KFinal combines the removal and terminal estimates for k at least 3 and uses the separate proof in TwoPrimitive at k = 2.
* KCutoff proves a finite weighted transfer lemma before applying it to real powers. KStatement gives the set predicates and the real-cutoff results.
* KStrict strengthens the estimates needed for strict inequality. KEqual uses strictness whenever a member is composite. In the absence of a shared prime removed by the procedure, it uses induction on the set.
* KGrid indexes primes by pairs of natural numbers. The products correspond to graphs of integer affine functions, two of which agree at most once unless identical.
* KLower uses Chebyshev.pi_ge from Mathlib. It chooses enough primes between m and n, with m just above n to the power a. The padding argument inserts unused primes to deduce a finite support bound from any proposed universal cutoff inequality. For negative exponents it applies that bound to the singleton containing 4.

## Acknowledgment and citation

This work was developed with assistance from OpenAI Codex. The system helped develop the proofs, draft the manuscript, write the Lean formalization and check the numerical estimates. Corrections are welcome.

Yan Kaled, *The critical exponents of k-primitive sets*, research manuscript, version 1, 22 December 2026. These files accompany that manuscript.
