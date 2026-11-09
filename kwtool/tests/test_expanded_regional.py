from urllib.parse import parse_qs, urlparse
from types import SimpleNamespace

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


@pytest.mark.parametrize("key,web_id", [
    ("regional_government", None),
    ("regional_development", "3185"),
    ("regional_natural_resources", "1568"),
    ("regional_housing", "3162"),
    ("regional_environment", "1756"),
])
def test_zhejiang_search_uses_its_official_web_id(key, web_id):
    adapter = registered_adapters()[key]
    site = adapter.sites["浙江省"]
    url = urlparse(site.start_url("中信证券"))
    params = parse_qs(url.query)
    assert url.hostname == "search.zj.gov.cn"
    assert params["serviceId"] == ["YcTOd1ftgC5dxzJ8RhCBN"]
    assert params["websiteid"] == ["330000000000"]
    assert params.get("webId") == ([web_id] if web_id else None)
    assert params["q"] == ["中信证券"]


def test_zhejiang_department_rejects_ignored_scope_parameter():
    adapter = registered_adapters()["regional_natural_resources"]
    url = adapter.sites["浙江省"].start_url("杭州银行")

    def scope(webid):
        field = SimpleNamespace(count=lambda: 1, input_value=lambda: webid)
        return SimpleNamespace(url=url, locator=lambda selector: field)

    assert adapter._query_proven(scope("1568"), "浙江省", "杭州银行", True)
    assert not adapter._query_proven(scope(""), "浙江省", "杭州银行", True)
    assert not adapter._query_proven(scope("3185"), "浙江省", "杭州银行", True)


@pytest.mark.parametrize("key,label", [
    ("regional_development", "市发展改革委"),
    ("regional_natural_resources", "市规划资源局"),
    ("regional_housing", "市住房城乡建设管理委"),
    ("regional_environment", "市生态环境局"),
])
def test_shanghai_shared_search_selects_visible_site_scope(key, label):
    adapter = registered_adapters()[key]
    site = adapter.sites["上海市"]
    assert site.scope_label == label
    assert urlparse(site.url).hostname == "search.sh.gov.cn"
    subject = "上海浦东发展银行股份有限公司"

    class SearchBox:
        def is_visible(self):
            return True

        def input_value(self):
            return subject

        def bounding_box(self):
            return {"x": 350, "y": 300, "width": 900, "height": 50}

    class SiteLabel:
        def is_visible(self):
            return page.selected

        def bounding_box(self):
            return {"x": 180, "y": 305, "width": 140, "height": 40}

        def click(self, **kwargs):
            assert page.picker_open
            page.selected = True

    class Page:
        selected = False
        picker_open = False

        def __init__(self):
            self.mouse = SimpleNamespace(click=self.open_picker)

        def open_picker(self, x, y):
            assert (x, y) == (325, 325)
            self.picker_open = True

        def locator(self, selector):
            if selector == "input":
                return SimpleNamespace(all=lambda: [SearchBox()])
            assert selector == "#siteModal"
            return SimpleNamespace(get_by_text=lambda text, exact: modal_label(text, exact))

        def get_by_text(self, text, exact):
            assert (text, exact) == (label, True)
            # The page also contains another matching link outside the picker.
            return SimpleNamespace(all=lambda: [SiteLabel(), SiteLabel()])

    def modal_label(text, exact):
        assert (text, exact) == (label, True)
        return SimpleNamespace(first=SiteLabel())

    page = Page()
    context = SimpleNamespace(wait_until=lambda ready, *args, **kwargs: assert_ready(ready))

    assert not adapter._scope_selected(page, site, subject)
    adapter._select_scope(context, page, site, subject)
    assert page.selected
    assert adapter._scope_selected(page, site, subject)


def assert_ready(ready):
    assert ready()


def test_shanghai_government_does_not_open_site_picker():
    adapter = registered_adapters()["regional_government"]
    site = adapter.sites["上海市"]
    assert site.scope_label == ""
    page = SimpleNamespace(locator=lambda selector: pytest.fail("site picker should stay closed"))
    adapter._select_scope(None, page, site, "上海浦东发展银行股份有限公司")
