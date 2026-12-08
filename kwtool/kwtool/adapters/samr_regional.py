"""Provincial profiles for regional_samr."""
import re
from urllib.parse import parse_qs, urlparse

from kwtool.adapters.search_regional import RegionalSite, _RegionalAdapter
from kwtool.adapters.paging_regional import Pager


class RegionalSamrAdapter(_RegionalAdapter):
    key = "regional_samr"
    display_name = "注册地省级市场监督管理局"
    sites = {
        "安徽省": RegionalSite("安徽省市场监督管理局",
            "https://amr.ah.gov.cn/site/search/31401332", ("amr.ah.gov.cn",), (), (),
            r"/site/search/31401332", ("keywords",),
            params=(("fuzzySearch", "true"),), direct_query="keywords"),
        "广东省": RegionalSite("广东省市场监督管理局", "https://search.gd.gov.cn/search/local_msg/144",
            ("search.gd.gov.cn",), ("input[name=keywords]",), ("button[type=submit]",),
            r"/search/(?:local_msg|all)/144", ("keywords",), direct_query="keywords"),
        "浙江省": RegionalSite("浙江省市场监督管理局", "https://zjamr.zj.gov.cn/",
            ("zjamr.zj.gov.cn", "search.zj.gov.cn"), ("#allkeyword",),
            ("input[onclick*='zjamrDoSearch']",), r"/api-gateway/jpaas-jsearch-web-server/search", ("q",)),
        "北京市": RegionalSite("北京市市场监督管理局", "https://scjgj.beijing.gov.cn/",
            ("scjgj.beijing.gov.cn", "www.beijing.gov.cn"), ("#qt",), ("#form1 input[type=submit]",),
            r"/so/s", ("qt",), empty_markers=("未能搜到您想要的内容",)),
        "上海市": RegionalSite("上海市市场监督管理局", "https://scjgj.sh.gov.cn/",
            ("scjgj.sh.gov.cn",), ("#searchword",), ("input.search_submit",),
            r"/kbym/", ("query",)),
    }
    pagers = {
        "安徽省": Pager(".search-list .search-title", "#page_new"),
        '广东省': Pager("#list-body .list-item, .list-body .list-item", "#page-list, .page-list"),
        '浙江省': Pager(".search-results-list__item", "[data-module=pagination]"),
        # .M-box11 belongs to the similar-information panel; .M-box pages
        # the actual search results at the bottom of the main list.
        # Its last-page "next" link may remain enabled until clicked. Rely on
        # the numbered links, which reflect the actual available result pages.
        '北京市': Pager(".search-result-header", ".M-box", numbered_only=True),
        '上海市': Pager(".maya-result-item", ".pagination"),
    }

    def _before_print(self, page, province, subject):
        if province == "安徽省":
            self._restore_search_input(page, province, subject, "#search_keywords")

    def _turn_page(self, context, page, scope, province, number, signature):
        if province != "安徽省":
            return super()._turn_page(context, page, scope, province, number, signature)

        # The search response provides the page count before its script builds
        # the numbered links. An empty pager can still be loading.
        page_count = re.search(r'Ls\.pagination\("#page_new",[\s\S]*?\bpageCount:\s*(\d+)', scope.content())
        if page_count is None or number > int(page_count[1]):
            return False
        if not signature:
            raise RuntimeError("安徽省市场监督管理局未能识别文章列表，未保存不完整 PDF")

        # Match the target by its native page number even if the site rebuilds
        # the pagination links between Playwright calls.
        scope.locator(f'#page_new a[paged="{number}"]:visible').first.click()
        return True

    def _query_proven(self, scope, province, subject, proven):
        if province != "浙江省":
            return proven
        query = parse_qs(urlparse(scope.url).query)
        field = scope.locator("#webid")
        return (proven and query.get("websiteid") == ["330000000000"]
                and query.get("webId") == ["3397"]
                and field.count() > 0 and field.input_value() == "3397")
