"""Beijing municipal searches on the official city search service."""

from urllib.parse import parse_qs, urlparse

from kwtool.adapters.guangdong_regional import (
    RegionalDevelopmentAdapter, RegionalHousingAdapter, RegionalNaturalResourcesAdapter,
)
from kwtool.adapters.paging_regional import Pager
from kwtool.adapters.search_regional import RegionalSite, _RegionalAdapter


BEIJING_PAGER = Pager(".search-result-header", ".M-box", numbered_only=True)


def _site(name: str, host: str, code: str) -> RegionalSite:
    return RegionalSite(
        name, f"https://{host}/so/s", (host, "www.beijing.gov.cn"), (), (),
        r"/so/s", ("qt",), params=(("siteCode", code), ("tab", "all")),
        direct_query="qt", empty_markers=("未能搜到您想要的内容",),
    )


class RegionalGovernmentAdapter(_RegionalAdapter):
    key = "regional_government"
    display_name = "注册地省级人民政府"
    sites = {
        "北京市": _site("北京市人民政府", "www.beijing.gov.cn", "1100000088"),
        "广东省": RegionalSite(
            "广东省人民政府", "https://search.gd.gov.cn/search/mall/2",
            ("search.gd.gov.cn",), (), (), r"/search/mall/2", ("keywords",),
            direct_query="keywords", empty_markers=("抱歉，没有找到相关结果",)),
        "深圳市": RegionalSite(
            "深圳市人民政府门户网站（全市检索）", "https://search.gd.gov.cn/search/all/755001",
            ("search.gd.gov.cn",), (), (), r"/search/all/755001", ("keywords",),
            direct_query="keywords", empty_markers=("抱歉，没有找到相关结果",)),
        "上海市": RegionalSite(
            "上海市人民政府", "https://search.sh.gov.cn/search",
            ("search.sh.gov.cn",), (), (), r"/search", ("text",),
            params=(("siteId", "www.shanghai.gov.cn"),),
            direct_query="text", scope_label="上海市政府"),
    }
    pagers = {
        "北京市": BEIJING_PAGER,
        "广东省": Pager("#list-body .list-item, .list-body .list-item", "#page-list, .page-list"),
        "深圳市": Pager("#list-body .list-item, .list-body .list-item", "#page-list, .page-list"),
        "上海市": Pager("#results .result-elm", "#searchMoreDiv", load_more=True),
    }

    def _query_proven(self, scope, province, subject, proven):
        if province == "上海市":
            return (proven and parse_qs(urlparse(scope.url).query).get("siteId")
                    == ["www.shanghai.gov.cn"])
        if province == "浙江省":
            query = parse_qs(urlparse(scope.url).query)
            webid = scope.locator("#webid")
            return (proven and query.get("websiteid") == ["330000000000"]
                    and "webId" not in query and webid.count() > 0
                    and webid.input_value() == "")
        return proven


for adapter, name, host, code in (
    (RegionalDevelopmentAdapter, "北京市发展和改革委员会", "fgw.beijing.gov.cn", "1100000011"),
    (RegionalNaturalResourcesAdapter, "北京市规划和自然资源委员会", "ghzrzyw.beijing.gov.cn", "1100000049"),
    (RegionalHousingAdapter, "北京市住房和城乡建设委员会", "zjw.beijing.gov.cn", "1100000159"),
):
    adapter.sites["北京市"] = _site(name, host, code)
    adapter.pagers["北京市"] = BEIJING_PAGER
