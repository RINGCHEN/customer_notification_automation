# GitHub 與 Codespaces 上架步驟

## 1. 建立 GitHub Repo

建議 repo 名稱：

```text
customer_notification_automation
```

## 2. 本機初始化 Git

```bash
git init
git add .
git commit -m "完成客戶通知自動化系統"
git branch -M main
```

## 3. 連接遠端 Repo

```bash
git remote add origin https://github.com/RINGCHEN/customer_notification_automation.git
git push -u origin main
```

## 4. Codespaces 開啟

```text
https://codespaces.new/RINGCHEN/customer_notification_automation?quickstart=1
```

## 5. Codespaces 中執行

```bash
uv run python main.py
uv run python main.py --event-type customer.created
uv run python main.py --send
```

## 6. 更新專案

```bash
git add .
git commit -m "更新客戶通知自動化系統"
git push
```
