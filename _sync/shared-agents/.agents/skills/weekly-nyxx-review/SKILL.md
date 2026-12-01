---
name: weekly-nyxx-review
description: >-
  This skill is now a lightweight compatibility entry for NYXX/Noyeon weekly
  Alibaba and OKKI review tasks. Use when the user says 每周复盘, 本周客户复盘, NYXX
  weekly review, OKKI 周度商机审计, 成交复盘, 未成交客户卡点诊断, or 公海/同事客户归属审计. For the actual
  read-only weekly Alibaba Inquiry/TM/RFQ and OKKI CRM workflow, use
  alibaba-okki-weekly-lead-audit.
---
# 已合并-每周复盘入口

## Status

This skill has been merged into:

`$alibaba-okki-weekly-lead-audit`

Use that skill for the real weekly review workflow.

## Why

`weekly-nyxx-review` and `alibaba-okki-weekly-lead-audit` both covered:
- Alibaba Inquiry / TM weekly review.
- OKKI customer ownership checks.
- Private / public / colleague-owned / not-found classification.
- Read-no-reply customers.
- Follow-up scripts.
- Weekly CRM report.

To reduce duplicate behavior and keep the workflow stable, this skill is now only a compatibility trigger.

## Routing Rule

When this skill is triggered, immediately route to `alibaba-okki-weekly-lead-audit`.

Do not run a separate workflow here.

## Continuation Prompt Rule

At the end of any compatibility response, add:

`输入 *** 继续下一步：进入「阿里&OKKI周度复盘」，按只读方式整理本周客户、OKKI 状态和英文跟进建议。`
