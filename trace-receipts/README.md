# Trace Receiptstitle: Trace Receipts
emoji: 🔍
colorFrom: blue
colorTo: green
sdk: static
pinned: false
license: apache-2.0
short_description: Estate receipt trust plane, verify live in browser
---

# Trace Receipts v0.1 (SZL receipt trust plane)

Kimi LAP150 verdict: "Ship the receipt trust plane... make the heatmap a verifier rather than a badge renderer."
This Space is that plane, client-only and fail-closed:

- LIVE VERIFY: every pinned artifact below is fetched live in your browser and its sha256 is recomputed
  via WebCrypto. PASS means byte-exact match against the pinned digest. FAIL means mismatch (shown, not hidden).
  UNKNOWN means the fetch failed (private corpus, network, etc) and the cell renders UNKNOWN, never PASS.
- RECEIPT COPIES: /receipts/ holds public, secret-scanned copies of the LAP149 Fahlgren study pack and the
  LAP150 frontier-push pack (10 files). Digests are pinned from publish-time readbacks of the wave-logs
  corpus at commits ff8eaa0c (lap149) and 6e3db368 (lap150).
- PRIVATE CORPUS DISCLOSED: the wave-logs dataset itself is private; pinned-only entries attempt a live
  fetch and honestly show UNKNOWN (401) for them. No digest is ever displayed as verified without a live byte match.
- ZERO FABRICATION: every expected digest on this page was computed from the actual published bytes.

Provenance: SZLHOLDINGS/wave-logs mesh/2026-12-09/ouroboros/lap151-trustplane/ receipt pack.
[executed on device: betterwithage (1c6b1e9d-a01b-4556-ae44-5094f2b7d73b)]