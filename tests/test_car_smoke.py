from __future__ import annotations

import responses
from playwright.sync_api import Page, expect

from config.settings import settings
from pages.car_service_page import CarOrder, CarServicePage
from tests.conftest import register_h5_routes


def test_car_service_smoke(page: Page, api_client) -> None:
    order_id = "CAR-ORDER-001"
    register_h5_routes(page, order_id)

    page.route(
        "**/callback/third-party**",
        lambda route: route.fulfill(status=200, body="ok"),
    )

    car_page = CarServicePage(page)
    car_page.goto(f"{settings.base_url}{settings.wechat_entry_path}")
    car_page.fill_order(
        CarOrder(
            pickup="虹桥机场",
            dropoff="浦东机场",
            date="2025-03-01",
        )
    )
    car_page.submit()
    car_page.wait_for_url("**/h5/confirm?order_id=*")
    car_page.assert_confirm_page(order_id)

    response = page.request.post(f"{settings.base_url}/callback/third-party", data="ok")
    expect(response).to_be_ok()

    with responses.RequestsMock() as mock:
        mock.add(
            responses.GET,
            f"{settings.api_base_url}/orders/{order_id}",
            json={"order_id": order_id, "status": "CONFIRMED"},
            status=200,
        )
        order_detail = api_client.get_order(order_id)
        assert order_detail["status"] == "CONFIRMED"
