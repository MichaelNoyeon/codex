# Remote Snapshots & Cloud Weekly Automation (`shared/remote_snapshots/`)

本目录存放供云端定时任务（每周一 `07:30 CST` 三店趋势选品、独立站对标与发品执行包）使用的 **100% 脱敏静态快照** 与 **零外部依赖飞书完整版直投引擎**。

## 资产清单
- `catalog_3brands_public.json`：三大独立垂直品牌（`Noyeon` 面护体护 / `Xunxing` 女性私护 Yoni / `Xinyang` 专业护发 6 大线）公开 SKU 底盘与空白缺口矩阵（446 条脱敏 SKU）。
- `export_catalog_3brands_public.py`：本地脱敏导出脚本（内置 Fail-Closed 零泄漏门禁）。
- `cloud_weekly_3brand_runner.py`：GitHub Actions 云端执行器（纯 Python 3.11 标准库，0 `pip install`；Google Search 联网检索 → 锚定快照合成 JSON → 确定性合规门禁与自动修复 → 渲染交互式 HTML 看板 / Markdown / JSON → 直发完整版至飞书）。
- 对应云端工作流（`.github/workflows/noyeon-weekly-3brand-report.yml`）：每周日 `23:30 UTC`（即**每周一 `07:30 CST`**）自动运行，支持一键手动触发与 90 天云端存档。

## 云端上线需在 GitHub Secrets 配置的 4 个密钥（零密码入库）
在仓库 **Settings → Secrets and variables → Actions → New repository secret** 中填入（均可直接从本机 `~/.gemini/config/mobile_push.local.json` 复制）：
1. `GEMINI_API_KEY`：Gemini API Key
2. `FEISHU_APP_ID`：飞书应用 App ID
3. `FEISHU_APP_SECRET`：飞书应用 App Secret
4. `FEISHU_RECEIVE_ID`：接收者 ID（对应 `open_id` 或群 `chat_id`）

*(可选：`FEISHU_RECEIVE_ID_TYPE` 默认 `open_id`；`GEMINI_MODEL` 默认 `gemini-2.5-flash`；也可改配 `FEISHU_WEBHOOK_URL` 走群机器人卡片。)*

## 刷新本地脱敏快照
```bash
python export_catalog_3brands_public.py --data-dir "<path-to-product-kb-data>"
```
确认输出 `Zero-leakage audit: PASS` 后同步推上 GitHub 即可。
