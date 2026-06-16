---
name: alibaba-okki-weekly-lead-audit
description: Read-only weekly CRM audit for Noyeon Alibaba International Station Inquiry/TM leads and OKKI customer status. Use when reviewing the last 7 days of Alibaba inquiries and TM messages, building structured lead lists, matching customers in OKKI, classifying private/public/colleague-owned/not-found customers, reviewing private customer follow-up history, identifying read-no-reply customers, generating English follow-up advice, and producing a Chinese-first weekly CRM report. Never write to OKKI, send messages, claim public customers, change ownership, merge, delete, transfer, or click Send/Submit/Claim/Transfer/Delete/Merge/Change Owner.
---

# 每周周报

## 目标

执行阿里巴巴国际站与 OKKI 的周度客户复盘。第一期只做读取、整理、匹配、分析和周报输出。

最终输出要求：

- 周报正文以中文为主。
- 统计、判断、客户分层、行动计划、人工复核项均使用中文表达。
- 客户跟进话术建议可以使用英文，便于直接给海外客户参考。
- 英文话术不得自动发送，只作为人工审核素材。

## 第一期范围

允许：

- 读取最近 7 天 Alibaba Inquiry 数据。
- 读取最近 7 天 Alibaba TM 数据。
- 生成结构化客户列表。
- 打开 OKKI 查询客户状态。
- 区分私海客户、公海客户、同事客户、OKKI 未找到客户。
- 只对私海客户读取最近跟进记录。
- 识别已读未回客户。
- 生成英文 follow-up 建议。
- 输出中文为主的周报。

禁止：

- 不自动写入 OKKI。
- 不自动发送消息。
- 不自动领取公海客户。
- 不修改客户归属。
- 不删除、合并、转移客户。
- 不点击 Send / Submit / Claim / Transfer / Delete / Merge / Change Owner。

## 检查点

不要一次性长时间跑完整流程。按检查点执行：

1. Alibaba data collection
2. Alibaba lead file review
3. OKKI customer matching
4. OKKI match result review
5. Private customer conversation review
6. Follow-up suggestion generation
7. Weekly report generation

每个检查点结束后，说明已生成或更新的文件，并等待用户确认是否继续。

## 浏览器规则

Chrome 只允许用于已登录后台的读取：

- 打开 Alibaba 后台并读取 Inquiry/TM。
- 打开 OKKI 并搜索客户。
- 读取客户归属状态。
- 只读取私海客户的跟进记录和会话历史。

遇到任何提交、发送、领取、转移、删除、合并、修改归属相关按钮或弹窗，立即停止并汇报。

## 本地文件

本项目默认读写：

- `input/`：用户导出的 Alibaba、OKKI 或人工整理输入。
- `output/alibaba_leads_weekly.csv`
- `output/okki_match_result.csv`
- `output/followup_advice.csv`
- `output/weekly_crm_report.md`

## 数据流程

1. 使用 `scripts/normalize_alibaba_leads.py` 将 Alibaba Inquiry/TM 导出表或人工 CSV/JSON 标准化。
2. 使用 `scripts/match_okki_customers.py` 根据 OKKI 导出表或人工匹配表归类客户。
3. 使用 `scripts/build_followup_suggestions.py` 生成英文跟进建议。
4. 使用 `scripts/build_weekly_report.py` 生成中文为主的周报。

## References

执行前读取：

- `references/crm_safety_rules.md`
- `references/noyeon_negotiation_master.md`
- `references/noyeon_company_profile.md`
- `references/noyeon_moq_rules.md`

输出周报和跟进建议时使用：

- `templates/weekly_report_template.md`
- `templates/followup_advice_template.md`
