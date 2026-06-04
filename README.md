# CSGHub Lite UI 自动化测试

基于 **Playwright + pytest** 的 [csghub-lite](https://github.com/OpenCSG/csghub-lite) Web UI 自动化测试套件。

采用 **Page Object Model (POM) + Component Pattern** 分层架构，覆盖 Dashboard、Marketplace、Library、Chat、Settings 等全部页面。

---

## 项目结构

```
csghub_lite_uitest/
├── config.py                    # 配置管理（base_url、超时、环境变量）
├── constants.py                 # 集中管理：路由路径、选择器、文案常量
├── conftest.py                  # pytest 全局 fixture（视口、视频录制）
├── pytest.ini                   # pytest markers 与默认参数
├── requirements.txt             # Python 依赖
│
├── utils/                       # 通用工具层
│   ├── wait_helper.py           #   显式等待封装
│   └── log_helper.py            #   结构化日志 + log_step 上下文管理器
│
├── components/                  # 可复用 UI 组件对象
│   ├── sidebar.py               #   侧边栏导航（跨页面复用）
│   ├── download_panel.py        #   下载进度面板
│   └── dialog.py                #   通用弹窗基类
│
├── pages/                       # Page Object Model 层（12 个页面对象）
│   ├── base_page.py             #   抽象基类（导航、等待、截图）
│   ├── dashboard_page.py        #   Dashboard（资源监控、运行模型、日志）
│   ├── marketplace_page.py      #   Marketplace（模型/数据集浏览）
│   ├── library_page.py          #   Library（本地模型管理）
│   ├── library_model_detail_page.py
│   ├── datasets_page.py         #   Datasets（数据集管理）
│   ├── chat_page.py             #   Chat（对话、模型选择、设置）
│   ├── image_gen_page.py        #   Image Generation（图像生成）
│   ├── ai_apps_page.py          #   AI Apps（应用管理）
│   ├── ai_app_shell_page.py     #   AI App Shell
│   ├── ai_gateway_page.py       #   AI Gateway（网关配置）
│   ├── settings_page.py         #   Settings（存储、语言、API Key 等）
│   └── pricing_page.py          #   Pricing
│
├── tests/                       # 测试用例层（90 个测试用例）
│   ├── conftest.py              #   页面级 fixture（自动导航 + 等待加载）
│   ├── test_navigation.py       #   全局导航与布局测试
│   ├── test_dashboard.py        #   Dashboard 测试
│   ├── test_marketplace.py      #   Marketplace 测试
│   ├── test_library.py          #   Library 测试
│   ├── test_datasets.py         #   Datasets 测试
│   ├── test_chat.py             #   Chat 测试
│   ├── test_image_gen.py        #   Image Generation 测试
│   ├── test_ai_apps.py          #   AI Apps 测试
│   ├── test_ai_gateway.py       #   AI Gateway 测试
│   ├── test_settings.py         #   Settings 测试
│   └── test_pricing.py          #   Pricing 测试
│
└── artifacts/                   # 运行产物（自动生成）
    ├── videos/                  #   每个测试的录制视频
    ├── screenshots/             #   失败截图
    └── traces/                  #   Playwright Trace 文件
```

---

## 快速开始

### 1. 环境要求

- Python ≥ 3.10
- [csghub-lite](https://github.com/OpenCSG/csghub-lite) 服务正在运行（默认 `http://localhost:11435`）

### 2. 安装依赖

```powershell
# 创建并激活虚拟环境（推荐）
python -m venv .venv
.venv\Scripts\Activate.ps1

# 安装 Python 依赖
pip install -r requirements.txt

# 安装 Playwright 浏览器
playwright install chromium
```

### 3. 运行测试

```powershell
# 运行全部测试
pytest

# 只运行 smoke 测试（核心功能快速验证）
pytest -m smoke

# 运行指定页面的测试
pytest tests/test_dashboard.py

# 运行指定测试类
pytest tests/test_navigation.py::TestLayout
```

---

## 配置

所有配置项均通过 **环境变量** 覆盖，无需修改代码：

| 环境变量 | 默认值 | 说明 |
|---------|--------|------|
| `CSGHUB_BASE_URL` | `http://localhost:11435` | 被测服务地址 |
| `CSGHUB_TIMEOUT` | `10` | 默认操作超时（秒） |
| `CSGHUB_NAV_TIMEOUT` | `30` | 页面导航超时（秒） |
| `CSGHUB_HEADLESS` | `true` | 是否无头模式（`false` 可显示浏览器窗口） |
| `CSGHUB_SLOW_MO` | `0` | 操作间隔（毫秒，调试时设为 100~500） |
| `CSGHUB_VIEWPORT_W` | `1280` | 视口宽度 |
| `CSGHUB_VIEWPORT_H` | `800` | 视口高度 |
| `CSGHUB_VIDEO_DIR` | `artifacts/videos` | 视频录制目录 |
| `CSGHUB_SCREENSHOT_DIR` | `artifacts/screenshots` | 截图保存目录 |

### 常用运行示例

```powershell
# 指定被测服务地址
$env:CSGHUB_BASE_URL = "http://192.168.1.100:11435"
pytest

# 有头模式调试（显示浏览器）
$env:CSGHUB_HEADLESS = "false"
$env:CSGHUB_SLOW_MO = "200"
pytest tests/test_chat.py

# 只跑 smoke 用例
pytest -m smoke
```

---

## 架构设计

### 分层架构

```
tests/          ← 测试用例：只调用 Page Object 方法，不包含选择器
    ↓
pages/          ← Page Object：封装选择器 + 业务操作
    ↓
components/     ← 可复用组件：Sidebar、Dialog 等跨页面共享
    ↓
utils/          ← 工具层：等待、日志等横切关注点
    ↓
config.py       ← 配置层：环境变量集中管理
constants.py    ← 常量层：路由、选择器、文案集中管理
```

### 设计原则

| 原则 | 说明 |
|------|------|
| **POM** | 选择器和操作逻辑封装在 Page 类中，测试用例只调用语义化方法 |
| **Component Pattern** | Sidebar、DownloadPanel 等跨页面组件独立封装，避免重复 |
| **配置外置** | 所有可变参数通过环境变量注入，支持 CI / 本地 / 不同环境 |
| **常量集中** | 路由路径、CSS 选择器集中在 `constants.py`，UI 变更只改一处 |
| **Fixture 分层** | 根 conftest 管浏览器上下文，tests/conftest 管页面对象注入 |
| **失败诊断** | 每个测试自动录制视频，失败时自动截图，支持 `log_step` 标记测试步骤 |

### 扩展新页面

```python
# pages/my_new_page.py
from pages.base_page import BasePage
from constants import Routes

class MyNewPage(BasePage):
    ROUTE = "/my-new-route"

    @property
    def some_element(self):
        return self._page.locator("div.some-class")

    def is_page_loaded(self) -> bool:
        return self.some_element.is_visible()

    def do_something(self) -> None:
        self.some_element.click()
```

```python
# tests/conftest.py 中添加 fixture
@pytest.fixture
def my_new_page(page: Page) -> MyNewPage:
    return _make_page(page, MyNewPage)
```

```python
# tests/test_my_new_page.py
def test_something(my_new_page: MyNewPage):
    my_new_page.do_something()
    assert my_new_page.some_element.is_visible()
```

---

## 测试标记

| Marker | 说明 |
|--------|------|
| `smoke` | 核心功能快速验证，适合每次提交前运行 |
| `regression` | 完整回归测试 |

```powershell
pytest -m smoke          # 只跑 smoke
pytest -m "not smoke"    # 排除 smoke
pytest -m regression     # 只跑 regression
```

---

## CI 集成示例

```yaml
# .github/workflows/ui-test.yml
name: UI Tests
on: [push, pull_request]

jobs:
  ui-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          playwright install --with-deps chromium

      - name: Start csghub-lite
        run: |
          # 启动被测服务（按项目实际情况调整）
          ./csghub-lite &
          sleep 5

      - name: Run UI tests
        run: pytest -m smoke --tb=short
        env:
          CSGHUB_BASE_URL: http://localhost:11435
          CSGHUB_HEADLESS: "true"

      - name: Upload artifacts
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: ui-test-artifacts
          path: artifacts/
```
