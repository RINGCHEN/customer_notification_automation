# 客戶通知自動化系統

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/RINGCHEN/customer_notification_automation?quickstart=1)

這是模組三實作專案，整合 HTTP、REST API、Python `requests`、Webhook payload、事件判斷、`.env` 設定與 GitHub Codespaces，完成一個可以真實執行的客戶通知自動化系統。

本專案預設使用 **dry-run 模式**，會模擬通知送出並寫入 log，不會真的呼叫外部通知服務。若要測試真實 HTTP POST，可加入 `--send`。

## 功能

- 讀取多種 Webhook event payload
- 驗證 event 基本格式
- 根據 `event_type` 產生通知內容
- 支援未知事件略過與防呆
- 使用 `requests.post()` 實際送出通知
- 支援 dry-run 安全示範模式
- 將通知結果寫入 `logs/notification_log.jsonl`
- 可在 GitHub Codespaces 線上執行

## 支援事件

| event_type | 說明 | 通知對象 |
|---|---|---|
| `customer.created` | 新增客戶 | 業務團隊 |
| `customer.high_value` | 高價值客戶 | 業務主管 |
| `complaint.created` | 客訴案件 | 客服團隊 |
| `order.cancelled` | 訂單取消 | 營運團隊 |
| `report.ready` | 報表完成 | 管理團隊 |
| 未知事件 | 不支援事件 | 略過通知 |

## 專案結構

```text
customer_notification_automation/
├─ .devcontainer/
│  └─ devcontainer.json
├─ docs/
│  └─ images/
├─ logs/
│  └─ .gitkeep
├─ scripts/
│  └─ generate_demo_images.py
├─ src/
│  ├─ __init__.py
│  ├─ config.py
│  ├─ event_handler.py
│  ├─ event_samples.py
│  └─ notification_client.py
├─ .env.example
├─ .gitignore
├─ CHECKLIST.md
├─ GITHUB_STEPS.md
├─ README.md
├─ main.py
└─ pyproject.toml
```

## 快速開始

```bash
uv sync
uv run python main.py
```

如果尚未安裝 uv：

```bash
pip install uv
uv sync
uv run python main.py
```

也可以直接使用 Python：

```bash
pip install requests python-dotenv pillow
python main.py
```

## 執行指定事件

```bash
uv run python main.py --event-type customer.created
uv run python main.py --event-type complaint.created
```

## 實際送出 HTTP POST

預設為 dry-run，不會真的送出 HTTP request。

若要測試實際 HTTP POST：

```bash
uv run python main.py --send
```

預設會送到：

```text
https://jsonplaceholder.typicode.com/posts
```

## .env 設定

複製 `.env.example` 成 `.env`：

```bash
cp .env.example .env
```

`.env` 範例：

```text
NOTIFICATION_API_TOKEN=demo_token
NOTIFICATION_API_URL=https://jsonplaceholder.typicode.com/posts
NOTIFICATION_TIMEOUT_SECONDS=10
NOTIFICATION_DRY_RUN=true
```

注意：`.env` 不可提交到 GitHub。

## 使用 GitHub Codespaces

1. 點選 README 上方的 `Open in GitHub Codespaces`
2. 等待線上 VS Code 環境建立完成
3. 在終端機執行：

```bash
uv run python main.py
```

4. 查看 `logs/notification_log.jsonl`

## 執行畫面

### Dry-run 模式處理多筆事件

![Dry-run 模式](docs/images/run-dry-run.png)

### 實際送出 HTTP POST

![實際送出 HTTP POST](docs/images/send-real-api.png)

## 學習重點

- Webhook payload 結構
- `event_type` 事件分流
- JSON-friendly dict/list
- `requests.post()` 使用方式
- `response.raise_for_status()`
- timeout 與例外處理
- `.env` 與 API token 安全
- GitHub Repo 與 Codespaces 交付

## 驗收方式

請依照 [CHECKLIST.md](CHECKLIST.md) 檢查。
