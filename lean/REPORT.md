# Lean coverage of the four numbered results

[The critical exponents of k-primitive sets](../critical-exponents.pdf) · Yan Kaled · Version 1

All four numbered claims have Lean proofs. The [audit](PaperAudit.lean) collects them in the namespace `KPrim.Paper`. The [statement audit](paper-audit.txt) shows the definitions, theorem types and axiom dependencies. The [build log](verification.txt) records compilation and kernel replay.

| Manuscript | Lean declaration | What Lean proves |
|---|---|---|
| Theorem 1 | [theorem1](PaperAudit.lean#L9) | For k ≥ 2 the sum of inverse kth roots over a finite k-primitive set is at most the sum over its distinct supporting primes. Equality holds exactly when every member is prime. |
| Corollary 2 | [corollary2](PaperAudit.lean#L20) | For each of the two classes, the admissible real exponents form the closed interval from 1/k to infinity. Both infima are 1/k. |
| Lemma 3 | [lemma3](PaperAudit.lean#L29) | Each surviving index has a composite divisor with the required weight bound and strict prime valuation inequalities. |
| Lemma 4 | [lemma4](PaperAudit.lean#L42) | For every real exponent β ≥ 2/3, the weighted sum over a family satisfying the antichain condition on each support is strictly less than p raised to β. |

## Definitions that affect the result

* [Primitive and Strong](KStatement.lean) quantify over sets of natural numbers greater than one. Ordinary primitivity tests products of up to k distinct other members. Strong primitivity uses multisets to allow repetitions. Both definitions include the harmless empty product, since no member divides one.
* Theorem 1 uses a finite set and takes the union of the prime factors of its members. Each supporting prime occurs once. The equality statement applies to that comparison.
* Corollary 2 allows infinite sets. For every real x ≥ 2, `mem_through` identifies the terms up to x. The right side of `Dominates` counts all primes up to x. The definitions of [tau and tauStrong](KLower.lean#L223) take the infimum over real exponents that work for all sets and all such cutoffs.

## How the proofs fit together

[The endpoint proof](KFinal.lean) handles k ≥ 3 by removal and a bound on the remaining weights. It calls a [separate proof for k = 2](TwoPrimitive.lean). [KEqual](KEqual.lean) proves the equality criterion. [KLower](KLower.lean) supplies the converse for Corollary 2, including negative exponents. The [module guide](README.md) gives more detail on differences between the formal and written arguments.

For Lemma 3, the paper fixes a surviving index. The Lean statement makes its hypotheses explicit. The remaining witness count h satisfies 0 < h ≤ k, no product of up to h other residual values covers the index, and no prime meets the removal rule there. The proof uses [lab_exists](KLabel.lean) to obtain a composite divisor, then specializes its weight bound to the least prime factor. These local hypotheses are internal to the argument. Theorem 1 and Corollary 2 require no assumption about the removal procedure.

For Lemma 4, the bound on the greatest prime factor means that every prime divisor is at most p. The [strict bound](KStrict.lean) gives the estimate at β = 2/3. After division by p raised to β, each term contains the ratio of the least prime factor to p raised to β. This ratio is at most one, so increasing β cannot increase the normalized sum. The audit proves this step for all real β ≥ 2/3.

## Scope of verification

The axiom reports for all four claims use only `propext`, `Classical.choice` and `Quot.sound`. No claim relies on a proof placeholder or an added mathematical axiom. The arithmetic script separately checks the small-prime table. Lean has its own proofs of the bounds it uses.

Lean checks the formal statements. The correspondence with the manuscript is explained above. The report covers the numbered results, not priority, historical claims or every intermediate calculation in the prose.
