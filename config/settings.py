from __future__ import annotations

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://wechat.example.com")
    api_base_url: str = os.getenv("API_BASE_URL", "https://api.example.com")
    wechat_entry_path: str = os.getenv("WECHAT_ENTRY_PATH", "/h5/car")


settings = Settings()
