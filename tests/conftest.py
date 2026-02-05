from __future__ import annotations

import json
from typing import Generator

import pytest
from playwright.sync_api import Browser, Page, Route, sync_playwright

from api.client import ApiClient
from config.settings import settings


@pytest.fixture(scope="session")
def browser() -> Generator[Browser, None, None]:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture()
def page(browser: Browser) -> Generator[Page, None, None]:
    context = browser.new_context(base_url=settings.base_url)
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture()
def api_client() -> ApiClient:
    return ApiClient(base_url=settings.api_base_url)


def h5_car_html() -> str:
    return """
<!doctype html>
<html lang="zh">
<head>
  <meta charset="utf-8" />
  <title>用车服务</title>
</head>
<body>
  <label>上车点 <input id="pickup" /></label>
  <label>下车点 <input id="dropoff" /></label>
  <label>日期 <input id="date" /></label>
  <button id="submit">提交</button>
  <script>
    const submitButton = document.getElementById('submit');
    submitButton.addEventListener('click', async () => {
      const payload = {
        pickup: document.getElementById('pickup').value,
        dropoff: document.getElementById('dropoff').value,
        date: document.getElementById('date').value
      };
      const response = await fetch('/api/orders', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const data = await response.json();
      window.location.href = `/h5/confirm?order_id=${data.order_id}`;
    });
  </script>
</body>
</html>
"""


def h5_confirm_html() -> str:
    return """
<!doctype html>
<html lang="zh">
<head>
  <meta charset="utf-8" />
  <title>订单确认</title>
</head>
<body>
  <div>订单号：<span id="order-id"></span></div>
  <script>
    const params = new URLSearchParams(window.location.search);
    const orderId = params.get('order_id');
    document.getElementById('order-id').textContent = orderId;
  </script>
</body>
</html>
"""


def register_h5_routes(page: Page, order_id: str) -> None:
    def handle_h5(route: Route) -> None:
        route.fulfill(body=h5_car_html(), content_type="text/html")

    def handle_confirm(route: Route) -> None:
        route.fulfill(body=h5_confirm_html(), content_type="text/html")

    def handle_order(route: Route) -> None:
        body = json.dumps({"order_id": order_id})
        route.fulfill(body=body, content_type="application/json", status=200)

    page.route("**/h5/car**", handle_h5)
    page.route("**/h5/confirm**", handle_confirm)
    page.route("**/api/orders", handle_order)
