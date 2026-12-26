# The critical exponents of k-primitive sets

[Paper](critical-exponents.pdf) · [LaTeX](critical-exponents.tex) · [Lean statements](lean/PaperAudit.lean) · [Coverage report](lean/REPORT.md) · [Verification log](lean/verification.txt) · [Report a correction](https://github.com/yankaled/k-primitive-sets/issues/new)

A set of integers greater than one is *k-primitive* if no member divides a product of at most $k$ distinct other members. How large must the exponent $\lambda$ be for the primes to maximize the sum of $n^{-\lambda}$ up to every cutoff?

For each integer $k\ge 2$, the exact threshold is

$$
\tau_k=\tau_k^{(\mathrm{s})}=\frac{1}{k}.
$$

The strong version allows repeated factors in the forbidden products. Both versions have the same threshold. This answers the question of [Chan, Lichtman and Pomerance](https://arxiv.org/pdf/2012.01677#page=3) about the exact value for $k=2$ and closes the gap they identified for general $k$.

## The endpoint inequality

For a finite $k$-primitive set $T$, let $\mathcal P(T)$ be the set of all primes dividing at least one member. Then

$$
\sum_{t\in T} t^{-1/k}\le \sum_{p\in\mathcal P(T)} p^{-1/k}.
$$

Equality holds exactly when every member of $T$ is prime. The [endpoint proof](lean/KFinal.lean) and [equality proof](lean/KEqual.lean) establish this in Lean. The [integer construction](lean/KGrid.lean) and [lower bound](lean/KLower.lean) show why each smaller exponent fails.

## Reproduction

The [Lean guide](lean/README.md) maps the proofs to the paper. [PaperAudit.lean](lean/PaperAudit.lean) collects Theorem 1, Corollary 2 and Lemmas 3 and 4. The [axiom reports](lean/paper-audit.txt) list only `propext`, `Classical.choice` and `Quot.sound`.

The recorded run compiled all 17 modules and replayed their declarations with Lean 4.34.1. The toolchain and Mathlib revision are pinned. With elan, Git and Python 3 installed, run the following commands from the repository root.

```sh
cd lean
lake update
lake exe cache get
lake env python3 check_paper.py
```

Run `latexmk -pdf critical-exponents.tex` from the repository root to rebuild the paper.

## Related research

[Sharp Erdős sums on primitive sets](https://github.com/yankaled/farhi-primitive-sets) studies when the primes maximize a translated Erdős sum and when the supremum is unattained.

## Acknowledgment and citation

This work was developed with assistance from OpenAI Codex. Corrections are welcome.

Yan Kaled, [*The critical exponents of k-primitive sets*](https://github.com/yankaled/k-primitive-sets/releases/download/v1.0.0/critical-exponents.pdf), Research manuscript, [v1.0.0](https://github.com/yankaled/k-primitive-sets/tree/v1.0.0), 22 December 2026.
