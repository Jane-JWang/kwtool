"""Browser fixture for registration-routed tax disclosure queries."""

from __future__ import annotations

import os
from pathlib import Path
from threading import Event
from urllib.parse import unquote

import pytest
from playwright.sync_api import Error as PlaywrightError, sync_playwright

from kwtool.adapters.base import RunContext, SiteUnavailable
from kwtool.adapters.sta_major_cases import SITES, DisclosureSite, StaMajorCasesAdapter


def test_registration_profiles_cover_existing_locations() -> None:
    assert set(SITES) == {"北京市", "上海市", "广东省", "浙江省", "深圳市"}
    assert StaMajorCasesAdapter.default_pdf_settings.scale == 0.35
    assert StaMajorCasesAdapter.required_kwargs == ("注册地",)


browser_only = pytest.mark.skipif(
    os.environ.get("KWTOOL_BROWSER_TESTS") != "1", reason="Set KWTOOL_BROWSER_TESTS=1 to run browser fixture")


@browser_only
@pytest.mark.parametrize("result", ["没有找到相关数据", "北京测试公司"])
@pytest.mark.parametrize("blocked_navigation", [False, True])
@pytest.mark.parametrize("action_tag,action_text", [("button", "查询"), ("div", "查 询")])
def test_beijing_search_waits_for_actual_response(
    tmp_path: Path, result: str, blocked_navigation: bool,
    action_tag: str, action_text: str, monkeypatch,
) -> None:
    monkeypatch.setitem(SITES, "北京市", DisclosureSite(
        "https://beijing.chinatax.gov.cn/bjsat/office/jsp/zdsswfaj/wwquery.jsp",
        "beijing.chinatax.gov.cn", ("#nsrmc",), ("table",)))
    subject = "北京测试公司"
    html = """<!doctype html><html><head><title>北京税务局公布栏</title></head><body>
    <label>纳税人名称：<input id='nsrmc'></label>
    <ACTION_TAG onclick="fetch('/query', {method:'POST', body:'nsrmc='+encodeURIComponent(
      document.querySelector('#nsrmc').value)}).then(r=>r.text()).then(t=>
      document.querySelector('#result').textContent=t)">ACTION_TEXT</ACTION_TAG>
    <table><tr><th>失信主体名称</th></tr><tr><td id='result'>没有找到相关数据</td></tr></table>
    </body></html>""".replace("ACTION_TAG", action_tag).replace("ACTION_TEXT", action_text)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome", headless=True)
        try:
            browser_context = browser.new_context()
            page = browser_context.new_page()

            def fulfill(route):
                if route.request.url.endswith("/query"):
                    assert subject in unquote(route.request.post_data)
                    route.fulfill(status=200, content_type="text/plain; charset=utf-8", body=result)
                else:
                    route.fulfill(status=200, content_type="text/html; charset=utf-8", body=html)

            browser_context.route("https://beijing.chinatax.gov.cn/**", fulfill)
            if blocked_navigation:
                original_goto = page.goto

                def interrupted_goto(*args, **kwargs):
                    original_goto(*args, **kwargs)
                    raise PlaywrightError("Page.goto: net::ERR_BLOCKED_BY_CLIENT")

                monkeypatch.setattr(page, "goto", interrupted_goto)
            adapter = StaMajorCasesAdapter()
            messages = []
            run = RunContext(
                browser=browser_context, page=page, pdf_path=tmp_path / "beijing.pdf",
                pdf_settings=adapter.default_pdf_settings, site_settings={},
                subject_kwargs={"注册地": "北京"}, stop_event=Event(),
                report_status=messages.append, artifacts=[],
            )
            adapter.run_one(run, subject)
            assert len(run.artifacts) == 1
            assert run.artifacts[0].read_bytes().startswith(b"%PDF")
            assert page.locator("#nsrmc").input_value() == subject
            assert page.locator("#result").inner_text() == result
            assert any("Continue to site" in message for message in messages) is blocked_navigation
        finally:
            browser.close()


@browser_only
def test_access_block_never_saves_pdf(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setitem(SITES, "北京市", DisclosureSite(
        "https://beijing.chinatax.gov.cn/bjsat/office/jsp/zdsswfaj/wwquery.jsp",
        "beijing.chinatax.gov.cn", ("#nsrmc",), ("table",)))
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome", headless=True)
        try:
            browser_context = browser.new_context()
            page = browser_context.new_page()
            browser_context.route("https://beijing.chinatax.gov.cn/**", lambda route: route.fulfill(
                status=412, content_type="text/html", body="<body>访问校验</body>"))
            adapter = StaMajorCasesAdapter()
            run = RunContext(
                browser=browser_context, page=page, pdf_path=tmp_path / "blocked.pdf",
                pdf_settings=adapter.default_pdf_settings, site_settings={},
                subject_kwargs={"注册地": "北京"}, stop_event=Event(),
                report_status=lambda _: None, artifacts=[],
            )
            run.wait_until = lambda ready, *_args, **_kwargs: (_ for _ in ()).throw(TimeoutError())
            with pytest.raises(SiteUnavailable, match="未显示查询表单"):
                adapter.run_one(run, "北京测试公司")
            assert not run.artifacts
        finally:
            browser.close()
