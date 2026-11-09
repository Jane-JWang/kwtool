from types import SimpleNamespace
from urllib.parse import parse_qs, urlparse

import pytest

from kwtool.adapters import registered_adapters


@pytest.mark.parametrize("key,host,code", [
    ("regional_development", "fgw.beijing.gov.cn", "1100000011"),
    ("regional_government", "www.beijing.gov.cn", "1100000088"),
    ("regional_natural_resources", "ghzrzyw.beijing.gov.cn", "1100000049"),
    ("regional_housing", "zjw.beijing.gov.cn", "1100000159"),
])
def test_beijing_searches_use_their_official_scope(key, host, code):
    adapter = registered_adapters()[key]
    site = adapter.sites["北京市"]
    url = urlparse(site.start_url("中信证券"))
    assert url.hostname == host
    assert url.path == "/so/s"
    assert parse_qs(url.query) == {"siteCode": [code], "tab": ["all"], "qt": ["中信证券"]}
    assert adapter.pagers["北京市"].numbered_only
    assert adapter.default_pdf_settings.scale == 0.35


def test_beijing_government_rejects_unconfigured_registration_before_navigation():
    context = SimpleNamespace(site_settings={"max_pages": 1}, subject_kwargs={"注册地": "福建省"})
    with pytest.raises(ValueError):
        registered_adapters()["regional_government"].run_one(context, "中信证券")
