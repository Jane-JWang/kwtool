"""Print the SSE bond information page for an exact bond abbreviation or code."""

from __future__ import annotations

import re
from urllib.parse import urlencode, urlparse

from playwright.sync_api import Error as PlaywrightError, TimeoutError as PlaywrightTimeoutError

from kwtool.adapters.base import RunContext, SiteAdapter, SiteUnavailable
from kwtool.models import PdfSettings


HOME_URL = "https://bond.sse.com.cn/home/"
DETAIL_URL = "https://bond.sse.com.cn/disclosure/info/index.shtml"


def bond_detail_url(code: str) -> str:
    if not re.fullmatch(r"\d{6}", code):
        raise ValueError("债券代码必须为六位数字")
    return f"{DETAIL_URL}?{urlencode({'BONDCODE': code})}"


def matching_bonds(bonds: dict[str, list[str]], subject: str) -> list[tuple[str, str]]:
    """Use the same bond catalogue that powers the site's suggestion list."""
    name = subject.strip()
    return [(code, data[0]) for code, data in bonds.items()
            if re.fullmatch(r"\d{6}", code) and data and (code == name or data[0] == name)]


class SseBondAdapter(SiteAdapter):
    key = "sse_bond"
    display_name = "上交所债券信息网"
    default_pdf_settings = PdfSettings(scale=0.35, print_background=True)

    def run_one(self, context: RunContext, subject: str) -> None:
        page = context.page
        context.report_status(f"正在查询上交所债券：{subject}")
        try:
            response = page.goto(HOME_URL, wait_until="domcontentloaded", timeout=60000)
        except PlaywrightError as exc:
            raise SiteUnavailable(f"无法打开上交所债券信息网：{exc}") from exc
        if (urlparse(page.url).hostname != "bond.sse.com.cn"
                or response is not None and response.status >= 400):
            raise SiteUnavailable(f"上交所债券信息网首页不可用：{page.url}")
        context.wait_until(lambda: page.evaluate("typeof getAllBonds === 'function'"),
                           "等待债券简称目录加载", timeout_seconds=60)
        matches = matching_bonds(page.evaluate("getAllBonds()"), subject)
        if not matches:
            raise ValueError(f"上交所债券信息网未找到完全匹配的债券简称或代码：{subject}")
        if len(matches) > 1:
            codes = "、".join(code for code, _ in matches)
            raise ValueError(f"债券简称“{subject}”对应多个代码（{codes}），请改用六位债券代码")
        code, abbreviation = matches[0]
        context.check_stop()
        url = bond_detail_url(code)
        context.report_status(f"正在打开债券信息：{code} {abbreviation}")
        try:
            response = page.goto(url, wait_until="domcontentloaded", timeout=60000)
        except PlaywrightError as exc:
            raise SiteUnavailable(f"无法打开债券信息页面：{exc}") from exc
        parsed = urlparse(page.url)
        if (parsed.hostname != "bond.sse.com.cn" or parsed.path != "/disclosure/info/index.shtml"
                or response is not None and response.status >= 400):
            raise SiteUnavailable(f"债券信息页面不可用：{page.url}")
        context.wait_until(
            lambda: page.evaluate("""([code, name]) => {
                const table = document.querySelector('.bond_details_table1.mbHidden');
                return table?.querySelector('#BOND_CODE')?.textContent?.trim() === code
                    && table?.querySelector('#BOND_ABBR')?.textContent?.trim() === name;
            }""", [code, abbreviation]),
            f"等待“{abbreviation}”债券基本要素加载", timeout_seconds=90,
        )
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except PlaywrightTimeoutError:
            # Market quotes can keep polling after the bond details are ready.
            pass
        page.evaluate("document.fonts.ready")
        page.emulate_media(media="screen")
        page.evaluate("window.scrollTo(0, 0)")
        context.capture_diagnostic(f"sse-bond-{code}-ready-to-print", page)
        context.report_status(f"正在打印债券信息：{code} {abbreviation}")
        saved = context.save_pdf(page)
        context.report_status(f"已保存上交所债券信息：{saved}")
