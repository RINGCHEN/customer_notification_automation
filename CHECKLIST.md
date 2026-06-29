# 可重跑檢查清單

## 1. 專案結構

- [ ] `main.py` 存在
- [ ] `src/config.py` 存在
- [ ] `src/event_samples.py` 存在
- [ ] `src/event_handler.py` 存在
- [ ] `src/notification_client.py` 存在
- [ ] `.env.example` 存在
- [ ] `.gitignore` 已排除 `.env`
- [ ] `.devcontainer/devcontainer.json` 存在

## 2. 環境與執行

- [ ] 可執行 `uv sync`
- [ ] 可執行 `uv run python main.py`
- [ ] 可執行 `uv run python main.py --event-type customer.created`
- [ ] 可執行 `uv run python main.py --event-type complaint.created`
- [ ] 可執行 `uv run python main.py --send`
- [ ] Codespaces 可開啟並執行

## 3. Webhook 事件

- [ ] `customer.created` 會產生新增客戶通知
- [ ] `customer.high_value` 會產生高價值客戶通知
- [ ] `complaint.created` 會產生客訴通知
- [ ] `order.cancelled` 會產生訂單取消通知
- [ ] `report.ready` 會產生報表完成通知
- [ ] 未知事件會被略過，不會讓程式失敗

## 4. 通知與 log

- [ ] dry-run 模式不會打外部 API
- [ ] dry-run 模式仍會寫入 log
- [ ] `--send` 模式會送出 HTTP POST
- [ ] timeout 與 RequestException 有被處理
- [ ] `logs/notification_log.jsonl` 有通知紀錄

## 5. GitHub 交付

- [ ] README 有 Codespaces 按鈕
- [ ] README 有執行方式
- [ ] README 有執行截圖
- [ ] `docs/images/` 有截圖
- [ ] GitHub repo 可以被 clone
- [ ] 同學可從 Codespaces 重跑
