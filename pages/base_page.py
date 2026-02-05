from __future__ import annotations

from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self, url: str) -> None:
        self.page.goto(url)

    def wait_for_url(self, url_pattern: str) -> None:
        expect(self.page).to_have_url(url_pattern)
