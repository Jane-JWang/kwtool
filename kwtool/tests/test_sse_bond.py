"""SSE bond abbreviation resolution and official detail URL."""

from urllib.parse import parse_qs, urlparse

import pytest

from kwtool.adapters import registered_adapters
from kwtool.adapters.sse_bond import DETAIL_URL, HOME_URL, SseBondAdapter, bond_detail_url, matching_bonds


def test_sse_bond_registration_and_print_defaults() -> None:
    adapter = registered_adapters()["sse_bond"]
    assert isinstance(adapter, SseBondAdapter)
    assert adapter.default_pdf_settings.scale == 0.35
    assert adapter.default_pdf_settings.print_background is True
    assert HOME_URL == "https://bond.sse.com.cn/home/"


def test_sse_bond_uses_exact_catalogue_match() -> None:
    bonds = {"244144": ["25京保03", "公司债券"], "244145": ["25京保031", "公司债券"]}
    assert matching_bonds(bonds, " 25京保03 ") == [("244144", "25京保03")]
    assert matching_bonds(bonds, "244144") == [("244144", "25京保03")]
    assert matching_bonds(bonds, "京保03") == []


def test_sse_bond_detail_url_accepts_only_six_digit_code() -> None:
    parsed = urlparse(bond_detail_url("244144"))
    assert parsed.hostname == "bond.sse.com.cn"
    assert parsed.path == urlparse(DETAIL_URL).path
    assert parse_qs(parsed.query) == {"BONDCODE": ["244144"]}
    with pytest.raises(ValueError, match="六位数字"):
        bond_detail_url("25京保03")
