# An unbounded gap for independent feedback vertex sets in claw-free graphs. Answering the question of Dabrowski, Johnson, Paesani, Paulusma and Zamaraev

**Authors:** Haobo Ma, Wenlin Zhang

A fourteen-vertex line graph answers Open Problem 2 of Dabrowski, Johnson, Paesani, Paulusma and Zamaraev (European Journal of Combinatorics 117, 103821, §5, p. 21) affirmatively. Four vertices suffice to destroy all cycles, but five are needed if the deleted vertices must be independent. The obstruction is that no matching of four edges in the underlying graph leaves a spanning path. Joining copies gives an unbounded additive gap in connected claw-free near-bipartite graphs. For r ≥ 3, tracking cycle rank shows that in K₁,ᵣ-free near-bipartite graphs the independent minimum is at most 2r − 3 times the ordinary minimum.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25582934](https://doi.org/10.5281/zenodo.25582934)
- Concept DOI: [https://doi.org/10.5281/zenodo.25582933](https://doi.org/10.5281/zenodo.25582933)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [dabrowski-et-al-2024-open-problem-2](https://mathesis-omega-research.apps.chrono-ai.fun/papers/dabrowski-et-al-2024-open-problem-2?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). An unbounded gap for independent feedback vertex sets in claw-free graphs. Answering the question of Dabrowski, Johnson, Paesani, Paulusma and Zamaraev. Mathesis, version 1. https://doi.org/10.5281/zenodo.25582934

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bf4be44ce6c232eb495d75eb5a4f94f1e890a613/D5/S3/Combinatorics/Graph/VertexDeletion/DabrowskiIndependentFeedback.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bf4be44ce6c232eb495d75eb5a4f94f1e890a613/D5/S3/Combinatorics/Graph/VertexDeletion/DabrowskiIndependentFeedback.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bf4be44ce6c232eb495d75eb5a4f94f1e890a613/D5/S3/Combinatorics/Graph/VertexDeletion/DabrowskiIndependentFeedback.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/bf4be44ce6c232eb495d75eb5a4f94f1e890a613/D5/S3/Combinatorics/Graph/VertexDeletion/DabrowskiIndependentFeedback.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
