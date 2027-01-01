# Polynomial multipliers for gibonacci sequences: Answering the question of Glampe, Joshi, Malla, Richey and Wright

**Authors:** Haobo Ma, Wenlin Zhang

We answer the multiplier question of Glampe et al. (2026, arXiv:2610.15131v1, p. 2, after (10)) by classifying all positive k for which G(kn) is a polynomial of degree at most k in G(n) with fixed coefficients up to parity signs. We prove the converse to their real-root constructions. Comparison of characteristic powers reduces the growing nonreal case to periodic factors whose nonzero values must have equal magnitude when k > 1 and the target is nonzero. For seeds (1,0) and coefficients (t,−t²) with |t| ≥ 2, precisely k ≡ 1 (mod 6) work, and the polynomial is uniquely X^k.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25862115](https://doi.org/10.5281/zenodo.25862115)
- Concept DOI: [https://doi.org/10.5281/zenodo.25862114](https://doi.org/10.5281/zenodo.25862114)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [glampe-2026-six-period-multipliers](https://mathesis-omega-research.apps.chrono-ai.fun/papers/glampe-2026-six-period-multipliers?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2027). Polynomial multipliers for gibonacci sequences: Answering the question of Glampe, Joshi, Malla, Richey and Wright. Mathesis, version 1. https://doi.org/10.5281/zenodo.25862115

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/eb2df226a001db96b9811a09f8b2bf89eee48a1d/D5/S1/Recurrence/GlampeSixPeriodMultipliers.lean#L85) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/eb2df226a001db96b9811a09f8b2bf89eee48a1d/D5/S1/Recurrence/GlampeSixPeriodMultipliers.lean#L85) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/eb2df226a001db96b9811a09f8b2bf89eee48a1d/D5/S1/Recurrence/GlampeSixPeriodMultipliers.lean#L85) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/eb2df226a001db96b9811a09f8b2bf89eee48a1d/D5/S1/Recurrence/GlampeSixPeriodMultipliers.lean#L85) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
