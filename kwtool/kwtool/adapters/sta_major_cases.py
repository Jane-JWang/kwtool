"""Major tax violation disclosure queries routed by registration location."""

from __future__ import annotations

import re
import time
from dataclasses import dataclass
from urllib.parse import unquote, urlparse

from playwright.sync_api import Error as PlaywrightError

from kwtool.adapters.base import RunContext, SiteAdapter, SiteUnavailable
from kwtool.adapters.search_regional import resolve_province
from kwtool.models import PdfSettings


@dataclass(frozen=True)
class DisclosureSite:
    url: str
    host: str
    input_selectors: tuple[str, ...]
    result_selectors: tuple[str, ...]


# These are the destinations linked from the State Taxation Administration's
# national disclosure directory. Each bureau owns its own query form.
SITES = {
    "北京市": DisclosureSite(
        "http://beijing.chinatax.gov.cn/bjsat/office/jsp/zdsswfaj/wwquery.jsp",
        "beijing.chinatax.gov.cn", ("#nsrmc", "[name=nsrmc]", "[name=nsr_mc]"),
        ("table:has-text('失信主体名称')",),
    ),
    "上海市": DisclosureSite(
        "https://shanghai.chinatax.gov.cn/newxbwz/tycx/TYCXzdsswfajgblCtrl-init.pfv",
        "shanghai.chinatax.gov.cn", ("#nsrmc", "[name=nsrmc]"),
        ("table",),
    ),
    "广东省": DisclosureSite(
        "https://guangdong.chinatax.gov.cn/siteapps/webpage/gdtax/zdsswfaj/index.jsp",
        "guangdong.chinatax.gov.cn", ("#nsr_mc", "[name=nsr_mc]"),
        ("#manuscriptList",),
    ),
    "浙江省": DisclosureSite(
        "https://zhejiang.chinatax.gov.cn/col/col24411/index.html",
        "zhejiang.chinatax.gov.cn", ("[name=nsrmc]", "[name=nsr_mc]"),
        ("table",),
    ),
    "深圳市": DisclosureSite(
        "https://shenzhen.chinatax.gov.cn/mhsofpro/otherproject/wgtg/list.jsp",
        "shenzhen.chinatax.gov.cn", ("[name=nsrmc]", "[name=nsr_mc]"),
        ("table",),
    ),
}

EMPTY_MARKERS = ("没有找到相关数据", "没有检索到您要查询的信息", "此类信息查询暂无记录",
                 "暂无相关数据", "暂无数据", "无查询结果")
BLOCK_MARKERS = ("您的访问请求可能对网站造成安全威胁", "您的请求可能存在威胁",
                 "访问行为存在异常", "Access Denied")


def _official(url: str, site: DisclosureSite) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return host == site.host or host.endswith("." + site.host)


def _scopes(page):
    return (page, *page.frames[1:])


def _field(page, site: DisclosureSite):
    for scope in _scopes(page):
        for selector in site.input_selectors:
            for field in scope.locator(selector).all():
                if field.is_visible() and field.is_enabled():
                    return field
        # Older bureaus use table cells instead of HTML labels. Match the
        # adjacent input, never the unrelated site-wide header search box.
        for field in scope.locator("input[type=text], input:not([type])").all():
            if not field.is_visible() or not field.is_enabled():
                continue
            nearby = field.evaluate("""element => {
                const parent = element.closest('td, div, li, label') || element.parentElement;
                return (parent?.innerText || '') + ' ' +
                    (parent?.previousElementSibling?.innerText || '');
            }""")
            if "纳税人名称" in nearby or "失信主体名称" in nearby:
                return field
    return None


def _query_button(page):
    for scope in _scopes(page):
        for selector in ("a[onclick*='queryByKey_new']", "button:text-is('查询')",
                         "input[type=button][value=查询]", "input[type=submit][value=查询]",
                         "a:text-is('查询')", "button:text-is('检索')",
                         "input[type=button][value=检索]", "a:text-is('检索')"):
            for button in scope.locator(selector).all():
                if button.is_visible() and button.is_enabled():
                    return button
        for button in scope.locator("input[type=button], input[type=submit]").all():
            if (button.is_visible() and button.is_enabled()
                    and re.sub(r"\s+", "", button.get_attribute("value") or "") in {"查询", "检索"}):
                return button
        for label in ("查询", "检索"):
            for button in scope.get_by_text(re.compile(rf"^\s*{label[0]}\s*{label[1]}\s*$")).all():
                if button.is_visible() and button.is_enabled():
                    return button
    return None


def _captcha_present(page) -> bool:
    for scope in _scopes(page):
        for selector in ("#yzm", "[name=yzm]", "input[placeholder*='验证码']"):
            if any(field.is_visible() for field in scope.locator(selector).all()):
                return True
    return False


def _result_visible(page, site: DisclosureSite) -> bool:
    for scope in _scopes(page):
        body = scope.locator("body").inner_text(timeout=5000)
        if any(marker in body for marker in EMPTY_MARKERS):
            return True
        if any(control.is_visible() and (
                   control.locator("tr").count() > 1
                   or selector == "#manuscriptList" and control.locator(".select-list a, li a").count() > 0)
               for selector in site.result_selectors for control in scope.locator(selector).all()):
            return True
    return False


class StaMajorCasesAdapter(SiteAdapter):
    key = "sta_major_cases"
    display_name = "注册地国家税务总局全国公布栏"
    required_kwargs = ("注册地",)
    default_pdf_settings = PdfSettings(scale=0.35, print_background=True)

    def run_one(self, context: RunContext, subject: str) -> None:
        province = resolve_province(context.subject_kwargs.get("注册地", ""))
        site = SITES[province]
        page = context.page
        context.check_stop()
        context.report_status(f"正在打开{province}重大税收违法失信主体信息公布栏：{subject}")
        response = None
        try:
            response = page.goto(site.url, wait_until="domcontentloaded", timeout=60000)
        except PlaywrightError as exc:
            if "ERR_BLOCKED_BY_CLIENT" not in str(exc):
                raise SiteUnavailable(f"无法打开{province}公布栏：{exc}") from exc
            context.report_status(
                f"Chrome 提示该站点不安全；请在右侧 Chrome 手动点击 Continue to site，程序将自动继续：{subject}")

        def field_ready():
            return _field(page, site) is not None

        try:
            context.wait_until(field_ready, f"等待{province}查询表单；如有访问校验，请在 Chrome 完成",
                               timeout_seconds=120, user_action=True)
        except TimeoutError as exc:
            context.capture_diagnostic("tax-disclosure-form-missing", page)
            status = response.status if response else "未知"
            raise SiteUnavailable(f"{province}公布栏未显示查询表单（HTTP {status}），未保存 PDF") from exc
        if not _official(page.url, site):
            raise SiteUnavailable(f"{province}公布栏跳转至非预期网站：{page.url}")

        field = _field(page, site)
        assert field is not None
        field.fill(subject)
        if field.input_value() != subject:
            raise RuntimeError(f"{province}公布栏未能填写纳税人名称，未保存 PDF")

        completed_at = 0.0

        def on_response(result) -> None:
            nonlocal completed_at
            request = result.request
            payload = unquote(request.url + " " + (request.post_data or ""))
            if (_official(request.url, site) and subject in payload
                    and request.resource_type in ("document", "xhr", "fetch")
                    and result.status < 400):
                try:
                    reply = result.text().strip()
                except PlaywrightError:
                    return
                if reply not in ("emptyCode", "erroCode"):
                    completed_at = time.monotonic()

        page.context.on("response", on_response)
        try:
            button = _query_button(page)
            if _captcha_present(page):
                context.report_status(f"请在 Chrome 输入{province}公布栏验证码并点击查询：{subject}")
            elif button is not None:
                context.report_status(f"正在点击{province}公布栏查询按钮：{subject}")
                button.click()
            else:
                context.report_status(f"请在 Chrome 点击{province}公布栏查询按钮：{subject}")

            def results_ready() -> bool:
                if not _official(page.url, site):
                    return False
                body = page.locator("body").inner_text(timeout=5000)
                if any(marker in body for marker in BLOCK_MARKERS):
                    return False
                # The empty table can already be present before querying.
                return (completed_at > 0 and time.monotonic() - completed_at >= 0.5
                        and _result_visible(page, site))

            try:
                context.wait_until(results_ready, f"等待{province}公布栏查询结果：{subject}",
                                   timeout_seconds=180, user_action=_captcha_present(page))
            except TimeoutError as exc:
                context.capture_diagnostic("tax-disclosure-results-timeout", page)
                raise RuntimeError(f"{province}公布栏未能确认查询结果，未保存 PDF") from exc
        finally:
            page.context.remove_listener("response", on_response)

        page.evaluate("document.fonts.ready")
        page.emulate_media(media="screen")
        page.evaluate("window.scrollTo(0, 0)")
        saved = context.save_pdf(page)
        context.report_status(f"已保存{province}重大税收违法失信主体查询结果：{saved}")
