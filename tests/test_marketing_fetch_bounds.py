"""Regression coverage for bounded marketing fact retrieval."""

from io import BytesIO
from unittest.mock import patch

from szl_brand.marketing import facts


class Response(BytesIO):
    status = 200

    def __init__(self, body, content_type="application/json"):
        super().__init__(body)
        self.headers = {"Content-Type": content_type}
        self.read_sizes = []

    def read(self, size=-1):
        self.read_sizes.append(size)
        return super().read(size)


def test_oversized_json_is_unavailable():
    response = Response(b" " * 32 + b"[]")
    with patch.object(facts, "_MAX_RESPONSE_BYTES", 32, create=True):
        with patch.object(facts.urllib.request, "urlopen", return_value=response):
            assert facts.default_fetch("https://example.invalid") == (0, None, {})
    assert response.read_sizes == [33]


def test_json_at_limit_is_parsed():
    response = Response(b"[1]")
    with patch.object(facts, "_MAX_RESPONSE_BYTES", 3, create=True):
        with patch.object(facts.urllib.request, "urlopen", return_value=response):
            assert facts.default_fetch("https://example.invalid")[:2] == (200, [1])
    assert response.read_sizes == [4]


def test_html_reachability_does_not_read_body():
    response = Response(b"ignored", "text/html")
    with patch.object(facts.urllib.request, "urlopen", return_value=response):
        assert facts.default_fetch("https://example.invalid")[:2] == (200, None)
    assert response.read_sizes == []
