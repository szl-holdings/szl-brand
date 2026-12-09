[Reading 18 lines from start (total: 18 lines, 0 remaining)]

# szl-lean Theorem Sprint v1 (LAP150-FRONTIER-PUSH, 2026-12-08)

Four queued statements, authored from the Nemotron-3-ultra LAP149 verdict
(NEMOTRON_LAP149_PRIORITY: LeanProofHeatmap.dev) and the LAP149 Lean frontier pack:

| # | Theorem | Status |
|---|---------|--------|
| T1 | LambdaAggregator weighted-geometric-mean correctness | PROOF_PENDING |
| T2 | QEDRank stake-weighted monotonicity (slashing-safety) | PROOF_PENDING |
| T3 | DSSE receipt fail-closed verification | PROOF_PENDING |
| T4 | Winding-number inside-test correctness (LAP104N bridge) | PROOF_PENDING |

Fail-closed rules:
1. PROOF_PENDING means queued, never proved. The file uses explicit sorry-marked scaffolds.
2. Graduation to PROVED requires a lean-rlvr-proving-ground compile receipt.
3. DeepSeek-Prover best-first search may be wired in as compile-as-reward; every node
   expansion emits a DSSE receipt (per the Nemotron LAP149 wiring sketch).
Build order: T2, T1, T3, T4.
[executed on device: betterwithage (1c6b1e9d-a01b-4556-ae44-5094f2b7d73b)]