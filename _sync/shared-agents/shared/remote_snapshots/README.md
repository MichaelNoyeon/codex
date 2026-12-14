# Remote Snapshots & Cloud Weekly Automation (`shared/remote_snapshots/`)

本目录存放供远程自动化任务（每周一 `07:30 CST` 三店趋势选品、独立站对标与发品执行包）使用的 **100% 脱敏静态快照** 与 **零外部依赖云端执行引擎**。

## 资产清单
- `catalog_3brands_public.json`：三大独立垂直品牌（`Noyeon` 面护体护 / `Xunxing` 女性私护 Yoni / `Xinyang` 专业护发 6 大线）公开 SKU 底盘与空白缺口矩阵（446 条脱敏 SKU）。
- `export_catalog_3brands_public.py`：本地脱敏导出脚本（内置 Fail-Closed 零泄漏门禁）。
- `cloud_weekly_3brand_runner.py`：GitHub Actions 云端执行器（纯 Python 3.11 标准库，0 `pip install`；Google Search 联网检索 → 锚定快照合成 JSON → 确定性合规门禁与自动修复 → 渲染交互式 HTML 看板 / Markdown / JSON → TLS SMTP 直发 `gavinbjx@gmail.com`）。
- 对应云端工作流（位于仓库根 `.github/workflows/noyeon-weekly-3brand-report.yml`）：每周日 `23:30 UTC`（即**每周一 `07:30 CST`**）自动运行，并支持手动 `workflow_dispatch` 触发与 90 天云端 Artifact 存档。

## 云端上线前需在 GitHub Secrets 配置的 3 个必填密钥（严禁写入代码/仓库）
在仓库 **Settings → Secrets and variables → Actions → New repository secret** 中添加：
1. `GEMINI_API_KEY`：Gemini API Key（用于 Google Search Grounding 联网抓取与报告合成）。
2. `SMTP_USER`：发件邮箱（推荐直接用 `gavinbjx@gmail.com` 自己给自己发，到达率最高）。
3. `SMTP_PASS`：发件邮箱的 **16 位应用专用密码（App Password）**（Gmail：Google 账号 → 安全性 → 开启两步验证 → 应用专用密码）。

可选 Secrets / Variables：
- `REPORT_TO_EMAIL`（默认已锁定 `gavinbjx@gmail.com`）
- `SMTP_HOST`（默认 `smtp.gmail.com`）、`SMTP_PORT`（默认 `587`）
- `GEMINI_MODEL`（默认 `gemini-2.5-flash`，可按需改为 `gemini-2.5-pro`）
- `FEISHU_WEBHOOK_URL`（如填则发完邮件后同步推一条飞书精简提醒）

## 刷新本地脱敏快照
本地产品库更新后，运行：
```bash
python export_catalog_3brands_public.py --data-dir "<path-to-product-kb-data>"
```
确认输出 `Zero-leakage audit: PASS` 后推送至 GitHub，下周一云端任务自动读取最新底盘。
