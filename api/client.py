from __future__ import annotations

from dataclasses import dataclass
import requests


@dataclass(frozen=True)
class ApiClient:
    base_url: str

    def get_order(self, order_id: str) -> dict:
        response = requests.get(f"{self.base_url}/orders/{order_id}", timeout=5)
        response.raise_for_status()
        return response.json()
