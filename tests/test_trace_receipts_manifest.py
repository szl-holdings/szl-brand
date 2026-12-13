"""Trace Receipts source manifest contract (no network access)."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "trace-receipts"


def test_manifest_is_valid_json_with_unique_digest_pins():
    rows = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert isinstance(rows, list) and rows
    for row in rows:
        assert set(row) == {"url", "sha256"}
        assert isinstance(row["url"], str) and row["url"]
        assert re.fullmatch(r"[0-9a-f]{64}", row["sha256"])
    urls = [row["url"] for row in rows]
    assert len(urls) == len(set(urls))


def test_public_manifest_matches_browser_pins():
    rows = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    match = re.search(r"const MANIFEST = (\[.*?\]);", html, re.DOTALL)
    assert match is not None
    browser = json.loads(match.group(1))
    assert [row["url"] for row in rows] == [row["url"] for row in browser]
    # Private corpus digest reconciliation requires independent artifact evidence.
    private_prefix = "https://huggingface.co/datasets/SZLHOLDINGS/wave-logs/"
    public_rows = [row for row in rows if not row["url"].startswith(private_prefix)]
    public_browser = [
        {"url": row["url"], "sha256": row["sha256"]}
        for row in browser
        if not row["url"].startswith(private_prefix)
    ]
    assert public_rows
    assert public_rows == public_browser
