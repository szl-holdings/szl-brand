title: LeanProof Heatmap
emoji: 🧮
colorFrom: indigo
colorTo: blue
sdk: static
pinned: false
license: apache-2.0
short_description: Estate Lean proof frontier, live from the Hub
---

# LeanProof Heatmap (v0.1)

Browser-native proof-frontier heatmap for the SZL Holdings Lean estate, built in the Fahlgren
pattern (model-release-heatmap / webllm-playground lineage) and rebuilt estate-native:

- FAIL-CLOSED: if the Hub API cannot be reached, the app shows an honest error state. No fabricated cells, ever.
- LIVE DATA: every cell is computed from live huggingface.co API results (models, datasets, spaces).
- PROOF PENDING, NOT CLAIMED: the theorem sprint panel lists queued statements as PROOF_PENDING until the
  lean-rlvr-proving-ground emits a compile receipt. No theorem is displayed as proved without a receipt.
- RECEIPT NATIVE: provenance footer points at the wave-logs receipt pack for this Space.

Queued v0.2 (from the LAP149 Nemotron study): client-only lean4js kernel check, tactic-level replay
from DSSE proof receipts, WebGPU heat layers. Nothing here auto-downloads models.

Source and receipts: SZLHOLDINGS/wave-logs mesh/2026-12-08/ouroboros/frontier-push/lap150-frontier/
[executed on device: betterwithage (1c6b1e9d-a01b-4556-ae44-5094f2b7d73b)]