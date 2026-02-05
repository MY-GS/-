from __future__ import annotations

from dataclasses import dataclass
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


@dataclass(frozen=True)
class CarOrder:
    pickup: str
    dropoff: str
    date: str


class CarServicePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.pickup_input = page.locator("#pickup")
        self.dropoff_input = page.locator("#dropoff")
        self.date_input = page.locator("#date")
        self.submit_button = page.locator("#submit")
        self.order_id_text = page.locator("#order-id")

    def fill_order(self, order: CarOrder) -> None:
        self.pickup_input.fill(order.pickup)
        self.dropoff_input.fill(order.dropoff)
        self.date_input.fill(order.date)

    def submit(self) -> None:
        self.submit_button.click()

    def assert_confirm_page(self, expected_order_id: str) -> None:
        expect(self.order_id_text).to_have_text(expected_order_id)
