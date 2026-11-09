from urllib.parse import parse_qs, urlparse

import pytest

from kwtool.adapters import registered_adapters


@pytest.mark.parametrize("province,slug", [
    ("北京市", "beijing"), ("上海市", "shanghai"),
    ("浙江省", "zhejiang"), ("深圳市", "shenzhen"),
])
def test_national_agency_branches_keep_their_jurisdiction(province, slug):
    adapters = registered_adapters()
    csrc = adapters["regional_csrc"].sites[province]
    assert csrc.url == f"https://www.csrc.gov.cn/{slug}/"
    assert not csrc.direct_query

    nfra = adapters["regional_nfra"].sites[province]
    nfra_url = urlparse(nfra.start_url("中信证券"))
    assert nfra_url.path == f"/branch/{slug}/view/pages/index/jiansuo.html"
    assert parse_qs(nfra_url.query)["keyWords"] == ["中信证券"]

    safe = adapters["regional_safe"].sites[province]
    safe_url = urlparse(safe.start_url("中信证券"))
    assert safe_url.path == f"/{slug}/search/index.html"
    assert parse_qs(safe_url.query)["siteid"] == [slug]
    assert parse_qs(safe_url.query)["q"] == ["中信证券"]


@pytest.mark.parametrize("key,website_id", [
    ("regional_government", "330000000000"),
    ("regional_development", "3300000020"),
    ("regional_natural_resources", "3300000024"),
    ("regional_housing", "3300000025"),
    ("regional_environment", "3300000003"),
])
def test_zhejiang_search_uses_its_official_website_id(key, website_id):
    adapter = registered_adapters()[key]
    site = adapter.sites["浙江省"]
    url = urlparse(site.start_url("中信证券"))
    params = parse_qs(url.query)
    assert url.hostname == "search.zj.gov.cn"
    assert params["serviceId"] == ["YcTOd1ftgC5dxzJ8RhCBN"]
    assert params["websiteid"] == [website_id]
    assert params["q"] == ["中信证券"]
