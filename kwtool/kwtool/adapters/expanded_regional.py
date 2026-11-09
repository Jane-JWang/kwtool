"""Additional official branch searches for the five supported registrations."""

from kwtool.adapters.guangdong_regional import (
    RegionalCsrcAdapter, RegionalDevelopmentAdapter, RegionalEnvironmentAdapter,
    RegionalHousingAdapter, RegionalNaturalResourcesAdapter, RegionalNfraAdapter,
    RegionalSafeAdapter, RegionalTaxAdapter, RegionalPbocAdapter, _site,
)
from kwtool.adapters.beijing_regional import RegionalGovernmentAdapter
from kwtool.adapters.samr_regional import RegionalSamrAdapter
from kwtool.adapters.paging_regional import Pager
from kwtool.adapters.search_regional import RegionalSite


# These three national agencies publish separate branch portals for Shenzhen
# as well as the four province/municipality jurisdictions. Their branch search
# pages share the same templates as the existing Guangdong profiles.
BRANCHES = {
    "北京市": ("beijing", "北京"),
    "上海市": ("shanghai", "上海"),
    "浙江省": ("zhejiang", "浙江"),
    "深圳市": ("shenzhen", "深圳"),
}

for province, (slug, label) in BRANCHES.items():
    RegionalCsrcAdapter.sites[province] = _site(
        f"{label}证监局", f"https://www.csrc.gov.cn/{slug}/",
        ("www.csrc.gov.cn",), r"/guestweb4/s", "searchWord",
        inputs=("#form1 #searchWord",), buttons=("#form1 #button",), direct=False)
    RegionalCsrcAdapter.pagers[province] = RegionalCsrcAdapter.pager

    RegionalNfraAdapter.sites[province] = _site(
        f"国家金融监督管理总局{label}监管局",
        f"https://www.nfra.gov.cn/branch/{slug}/view/pages/index/jiansuo.html",
        ("www.nfra.gov.cn",),
        rf"/branch/{slug}/view/pages/index/jiansuo\.html", "keyWords")
    RegionalNfraAdapter.pagers[province] = RegionalNfraAdapter.pager

    RegionalSafeAdapter.sites[province] = _site(
        f"国家外汇管理局{label}分局",
        f"https://www.safe.gov.cn/{slug}/search/index.html",
        ("www.safe.gov.cn",), rf"/{slug}/search/index\.html", "q",
        params=(("siteid", slug), ("order", "releasetime")))
    RegionalSafeAdapter.pagers[province] = RegionalSafeAdapter.pager


ZHEJIANG_SEARCH = "https://search.zj.gov.cn/api-gateway/jpaas-jsearch-web-server/search"
ZHEJIANG_SERVICE = "YcTOd1ftgC5dxzJ8RhCBN"
ZHEJIANG_PAGER = Pager(".search-results-list__item", "[data-module=pagination]")


def _zhejiang_site(name: str, web_id: str = "") -> RegionalSite:
    params = (("serviceId", ZHEJIANG_SERVICE), ("websiteid", "330000000000"))
    if web_id:
        params += (("webId", web_id),)
    return RegionalSite(
        name, ZHEJIANG_SEARCH, ("search.zj.gov.cn",), (), (),
        r"/api-gateway/jpaas-jsearch-web-server/search", ("q",),
        params=params,
        direct_query="q")


# These webId values are copied from each agency's own search form. SiteIDCode
# is only a homepage identifier and does not scope the provincial search.
for adapter, name, web_id in (
    (RegionalGovernmentAdapter, "浙江省人民政府", ""),
    (RegionalDevelopmentAdapter, "浙江省发展和改革委员会", "3185"),
    (RegionalNaturalResourcesAdapter, "浙江省自然资源厅", "1568"),
    (RegionalHousingAdapter, "浙江省住房和城乡建设厅", "3162"),
    (RegionalEnvironmentAdapter, "浙江省生态环境厅", "1756"),
):
    adapter.sites["浙江省"] = _zhejiang_site(name, web_id)
    adapter.pagers["浙江省"] = ZHEJIANG_PAGER


SHANGHAI_SEARCH = "https://search.sh.gov.cn/search"
SHANGHAI_PAGER = RegionalGovernmentAdapter.pagers["上海市"]


for adapter, name, host, scope_label in (
    (RegionalDevelopmentAdapter, "上海市发展和改革委员会", "fgw.sh.gov.cn", "市发展改革委"),
    (RegionalNaturalResourcesAdapter, "上海市规划和自然资源局", "ghzyj.sh.gov.cn", "市规划资源局"),
    (RegionalHousingAdapter, "上海市住房和城乡建设管理委员会", "zjw.sh.gov.cn", "市住房城乡建设管理委"),
    (RegionalEnvironmentAdapter, "上海市生态环境局", "sthj.sh.gov.cn", "市生态环境局"),
):
    adapter.sites["上海市"] = RegionalSite(
        name, SHANGHAI_SEARCH, ("search.sh.gov.cn",), (), (),
        r"/search", ("text",), params=(("siteId", host),),
        direct_query="text", scope_label=scope_label)
    adapter.pagers["上海市"] = SHANGHAI_PAGER


RegionalEnvironmentAdapter.sites["北京市"] = RegionalSite(
    "北京市生态环境局", "https://sthjj.beijing.gov.cn/so/s",
    ("sthjj.beijing.gov.cn",), (), (), r"/so/s", ("qt",),
    params=(("tab", "all"), ("sourceCode", "1100000122")), direct_query="qt")
RegionalEnvironmentAdapter.pagers["北京市"] = Pager(
    ".search-result-header", ".M-box", numbered_only=True)

RegionalEnvironmentAdapter.sites["深圳市"] = _site(
    "深圳市生态环境局", "https://search.gd.gov.cn/search/all/755014",
    ("search.gd.gov.cn",), r"/search/(?:all|mall)/755014", "keywords")
RegionalEnvironmentAdapter.pagers["深圳市"] = RegionalDevelopmentAdapter.pager

# The Shenzhen tax homepage publishes this exact GET form and siteCode.
RegionalTaxAdapter.sites["深圳市"] = _site(
    "国家税务总局深圳市税务局",
    "https://shenzhen.chinatax.gov.cn/sztax/search/html/searchResult.html",
    ("shenzhen.chinatax.gov.cn",),
    r"/sztax/search/html/searchResult\.html", "searchWord",
    params=(("siteCode", "bm29360001"),))
RegionalTaxAdapter.pagers["深圳市"] = RegionalTaxAdapter.pager

RegionalTaxAdapter.sites["浙江省"] = _site(
    "国家税务总局浙江省税务局",
    "https://zhejiang.chinatax.gov.cn/searchfront/search.do",
    ("zhejiang.chinatax.gov.cn",), r"/searchfront/search\.do", "q",
    params=(("tpl", "1"), ("websiteid", "330100000000000")))
RegionalTaxAdapter.pagers["浙江省"] = Pager(
    ".con_left .jcse-result-box", ".con_left .uploadmore", load_more=True)

# Shanghai's tax bureau uses the WAS5 search form on its homepage.
RegionalTaxAdapter.sites["上海市"] = _site(
    "国家税务总局上海市税务局", "https://shanghai.chinatax.gov.cn/",
    ("shanghai.chinatax.gov.cn",), r"/was5/web/search", "searchword",
    inputs=("#pc_head_search",), buttons=("#search .button",),
    direct=False)
RegionalTaxAdapter.pagers["上海市"] = RegionalTaxAdapter.pager

RegionalSamrAdapter.sites["深圳市"] = RegionalSite(
    "深圳市市场监督管理局", "https://amr.sz.gov.cn/search/",
    ("amr.sz.gov.cn",), (), (), r"/search/", ("txt",),
    direct_query="txt")
RegionalSamrAdapter.pagers["深圳市"] = Pager(
    ".search-list li, .search-result li, .result-list li",
    ".pagination, .page")

# All four branch homepages expose the same PBOC search form and pageId.
for province, label in (
    ("北京市", "北京市分行"), ("上海市", "上海总部"),
    ("浙江省", "浙江省分行"), ("深圳市", "深圳市分行"),
):
    RegionalPbocAdapter.sites[province] = _site(
        f"中国人民银行{label}", "https://wzdig.pbc.gov.cn/search/pcRender",
        ("wzdig.pbc.gov.cn",), r"/search/pcRender", "q",
        params=(("pageId", "c177a85bd02b4114bebebd210809f691"),
                ("dr", "true")))
    RegionalPbocAdapter.pagers[province] = RegionalPbocAdapter.pager
