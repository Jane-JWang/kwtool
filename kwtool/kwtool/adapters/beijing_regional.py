"""Beijing municipal searches on the official city search service."""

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
    sites = {"北京市": _site("北京市人民政府", "www.beijing.gov.cn", "1100000088")}
    pagers = {"北京市": BEIJING_PAGER}


for adapter, name, host, code in (
    (RegionalDevelopmentAdapter, "北京市发展和改革委员会", "fgw.beijing.gov.cn", "1100000011"),
    (RegionalNaturalResourcesAdapter, "北京市规划和自然资源委员会", "ghzrzyw.beijing.gov.cn", "1100000049"),
    (RegionalHousingAdapter, "北京市住房和城乡建设委员会", "zjw.beijing.gov.cn", "1100000159"),
):
    adapter.sites["北京市"] = _site(name, host, code)
    adapter.pagers["北京市"] = BEIJING_PAGER
