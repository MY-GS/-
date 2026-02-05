# Playwright + pytest UI 自动化（微信公众号 H5 冒烟）

## 目录结构（推荐）

```
.
├─ api/                 # 接口/数据库访问封装
│  └─ client.py
├─ config/              # 配置与环境变量
│  └─ settings.py
├─ pages/               # Page Object 层
│  ├─ base_page.py
│  └─ car_service_page.py
├─ tests/               # pytest 用例与数据
│  ├─ conftest.py
│  └─ test_car_smoke.py
├─ pytest.ini
└─ requirements.txt
```

## 使用方式

```bash
pip install -r requirements.txt
playwright install
pytest
```

## 配置说明

- `BASE_URL`: 微信公众号 H5 域名（默认：`https://wechat.example.com`）
- `API_BASE_URL`: 核心业务 API 域名（默认：`https://api.example.com`）
- `WECHAT_ENTRY_PATH`: H5 入口路径（默认：`/h5/car`）

## 设计要点

- UI 仅覆盖冒烟关键路径（下单 -> 跳转确认页 -> 订单状态校验）。
- H5 页面通过路由拦截回填 mock 数据，确保页面可用与跳转正确。
- 核心业务通过 API 客户端校验订单状态。
- 第三方回调通过 Playwright route/mock 模拟。
- Page Object 封装便于长期维护与扩展。
