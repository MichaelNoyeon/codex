---
name: alibaba-okki-weekly-lead-audit
description: >-
  Use this skill for read-only weekly review of Noyeon Alibaba International
  Station inquiries, TM messages, RFQ leads, and OKKI CRM customer status.
  Trigger when the user asks for Alibaba weekly lead review, OKKI weekly audit,
  weekly customer follow-up report, read-no-reply customer list,
  private/public/colleague-owned customer classification, sales follow-up
  suggestions, or a Chinese weekly CRM report with English follow-up scripts.
  Never write to OKKI, send messages, claim public customers, change ownership,
  merge, delete, transfer, or click
  Send/Submit/Claim/Transfer/Delete/Merge/Change Owner.
---
# 阿里&OKKI周度复盘

## Skill Purpose

Use this skill to produce a read-only weekly CRM and Alibaba lead review for Noyeon B2B cosmetic OEM/ODM sales.

The goal is to turn recent Alibaba Inquiry/TM/RFQ activity and OKKI customer status into a practical Chinese weekly report, including lead classification, follow-up gaps, key customer opportunities, read-no-reply customers, and English follow-up suggestions.

Default to conservative, read-only behavior. Do not send, submit, claim, transfer, merge, delete, save, publish, or modify any backend data.

## When To Use

Use this skill when the user asks for:
- 阿里国际站每周客户复盘
- OKKI 周度商机/客户审计
- 最近 7 天 Inquiry / TM / RFQ 客户整理
- 私海 / 公海 / 同事客户 / 未找到客户分类
- 已读未回客户列表
- 本周重点客户跟进建议
- 英文 follow-up 话术
- 中文周报、快报、销售复盘

## Default Time Range

Interpret `本周` as the past 7 full days unless the user gives exact dates.

Always state the exact date range in the report, for example:
`统计范围：2026-06-01 至 2026-06-07`.

## Default Mode

Default to **Quick Mode** unless the user explicitly asks for **Execution Mode**, Chrome, Alibaba backend, or OKKI backend operation.

## Mode A: Quick Mode

Use Quick Mode when the user provides exported files, pasted tables, screenshots converted to text, or manually summarized customer data.

Allowed:
- Read only task-relevant local input files.
- Normalize Alibaba/OKKI information from user-provided data.
- Classify customers and produce a weekly report draft.
- Generate English follow-up suggestions.
- Identify missing information and backend checks needed.

Do not:
- Open Alibaba or OKKI backend.
- Ask for complete account exports unless necessary.
- Load full customer history by default.
- Process more than 3 customers deeply before producing a stage summary.

Preferred local inputs:
- `input/` for user-provided Alibaba, OKKI, CSV, Excel, JSON, or copied text.
- `data/company-profile-summary.md`
- `data/product-summary.md`
- `data/moq-policy.md`
- `data/sales-script-summary.md`

## Mode B: Execution Mode

Use Execution Mode only when the user explicitly asks to use Chrome to inspect Alibaba or OKKI.

Before backend reading:
1. Output a short execution plan.
2. Confirm target date range, salesperson/store if needed, and expected output.
3. Ask the user to finish login/CAPTCHA manually if needed.
4. Continue only after the user confirms the backend is ready.

Allowed in Chrome:
- Read Alibaba Inquiry/TM/RFQ pages.
- Read OKKI customer profile, owner, ownership type, last contact time, notes, and follow-up records.
- Search customers in OKKI.
- Read private-domain customer records only when needed for the report.
- Screenshot or summarize visible data for human review.

Forbidden without explicit human confirmation:
- Send / Submit / Claim / Transfer / Delete / Merge / Change Owner / Save / Publish.
- Write OKKI notes, tags, tasks, opportunity stages, customer fields, or ownership.
- Claim public-sea customers.
- Deep-analyze colleague-owned customers unless the user confirms permission.

If a page loads longer than 30 seconds, retry once. If it still fails, record the issue and ask for screenshots or copied text instead of looping.

## Data To Collect

Collect only fields needed for weekly review:
- Date range.
- Salesperson / store if available.
- Customer name / company.
- Country / region.
- Source: Inquiry, TM, RFQ, WhatsApp, email, OKKI.
- Product interest.
- Quantity / MOQ / customization need.
- Last message time.
- Customer reply status.
- Read-no-reply status.
- OKKI ownership: private, public sea, colleague-owned, not found, duplicate.
- OKKI current stage or follow-up status.
- Last follow-up record for private-domain customers.
- Order, sample, quotation, payment, or strong purchase signals.
- Blockers: price, MOQ, sample fee, packaging, formula, certificate, timeline, payment, no reply.

Do not copy full chat histories into the report. Extract the conversation essence: product, specs, quantity, timeline, objection, order signal, and next action.

## Workflow

### Step 1: Confirm Scope

Confirm or infer:
- Date range.
- Store/salesperson.
- Data source: user-provided files or Chrome backend.
- Expected output: summary, table, weekly report, follow-up scripts, or all.

### Step 2: Collect Alibaba Lead Activity

Extract recent Inquiry/TM/RFQ leads and standardize into a customer list.

Suggested columns:
- Customer
- Company
- Country
- Source
- Product
- Quantity
- Customization need
- Last message time
- Reply status
- Key demand
- Missing information

### Step 3: Match OKKI Status

Use OKKI as the source of truth for customer ownership.

Classify each customer:
- 私海客户
- 公海客户
- 同事客户
- OKKI 未找到
- 重复客户

Alibaba labels, folders, and salesperson display names are supporting evidence only.

### Step 4: Review Follow-Up Gaps

Identify:
- 已读未回客户
- 超过 24/48/72 小时未跟进客户
- 有明确需求但未报价客户
- 已报价未推进客户
- 样品沟通卡住客户
- MOQ/价格/包装/认证问题卡住客户

### Step 5: Select Key Customers

Select only the highest-value OKKI-confirmed private-domain customers for deep review, unless the user asks otherwise.

Use these signals:
- Clear product demand.
- Concrete quantity or order plan.
- Active communication.
- Strong brand/channel evidence.
- Sample/payment/order signal.
- Strategic product match for Noyeon.

For public-sea or colleague-owned customers, output audit list only unless the user confirms permission to analyze further.

### Step 6: Generate Follow-Up Advice

For each priority customer, produce:
- Current status.
- Main blocker.
- Recommended next action.
- English follow-up script.
- Whether human confirmation is needed.

English scripts must be buyer-safe and B2B-oriented. Avoid medical, therapeutic, absolute, or exaggerated cosmetic claims.

### Step 7: Produce Weekly Report

Write the report in Chinese first, with English only for customer-facing follow-up scripts.

When useful, use:
- `templates/weekly_report_template.md`
- `templates/followup_advice_template.md`

Use references only when needed:
- `references/crm_safety_rules.md`
- `references/noyeon_company_profile.md`
- `references/noyeon_moq_rules.md`
- `references/noyeon_negotiation_master.md`

## Output Format

```markdown
# 阿里&OKKI周度复盘

## 1. 本周结论
- 统计范围：
- 总体判断：
- 本周新增/活跃客户：
- 高优先级客户：
- 主要成交阻碍：
- 需要人工确认：

## 2. 数据概览
| 指标 | 数量 | 说明 |
|---|---:|---|
| Alibaba Inquiry/RFQ 客户 |  |  |
| TM 活跃客户 |  |  |
| OKKI 私海客户 |  |  |
| 公海客户 |  |  |
| 同事客户 |  |  |
| OKKI 未找到 |  |  |
| 已读未回 |  |  |

## 3. 客户分类表
| 客户 | 国家 | 产品 | 来源 | OKKI 状态 | 跟进状态 | 优先级 | 下一步 |
|---|---|---|---|---|---|---|---|

## 4. 重点客户复盘
### 客户名称
- 当前状态：
- 需求摘要：
- 关键机会：
- 主要阻碍：
- 建议动作：
- 英文跟进话术：

## 5. 已读未回/待跟进清单
| 客户 | 最后互动 | 卡点 | 建议跟进 |
|---|---|---|---|

## 6. 风险与人工复核项
- 归属需确认：
- 资料不足：
- 不建议自动操作：

## 7. 下周行动计划
- P0：
- P1：
- P2：

## 8. 阶段总结
- 已完成：
- 关键发现：
- 生成文件：
- 待确认问题：
- 下一阶段需要的最小上下文：
```

## Checkpoints

For long tasks, do not run the entire process silently. Use checkpoints:
1. Alibaba data collection.
2. Alibaba lead review.
3. OKKI customer matching.
4. OKKI result review.
5. Private customer follow-up review.
6. Follow-up suggestion generation.
7. Weekly report generation.

After each checkpoint, state what was generated or updated and ask whether to continue when backend work or broad data review is involved.

## Token Saving Rules

- Read summary files before full files.
- Do not load complete customer history unless the current customer is selected for deep review.
- Do not paste full webpages, full Excel files, or full chat records into context.
- Extract only relevant fields.
- If the task exceeds 20 minutes, 5 webpages, 3 customers for deep review, 1 spreadsheet, or 1 backend system, produce a stage summary before continuing.
- Keep final report practical and manager-ready; avoid generic sales advice.

## Local Files

Use these paths when the project provides them:
- `input/` for user-provided source data.
- `output/alibaba_leads_weekly.csv`
- `output/okki_match_result.csv`
- `output/followup_advice.csv`
- `output/weekly_crm_report.md`
- `logs/latest-task-summary.md`
- `logs/task-history.md`

If these paths do not exist in the current workspace, do not create broad folder structures unless the user asks. Mention the missing path and provide the report in chat or in the requested output location.

## Human Confirmation Rules

Always wait for human confirmation before:
- Sending any customer message.
- Saving or modifying OKKI/Alibaba records.
- Claiming public customers.
- Changing customer ownership.
- Merging, deleting, transferring, submitting, publishing, or bulk editing.
- Deep-analyzing colleague-owned customers.

## Final Response Requirements

At the end of the task, report:
- Completed work.
- Generated or updated files.
- Failed or blocked items.
- Recommended next step.

## Continuation Prompt Rule

At the end of the output, add a short continuation prompt so the user can chain the next step.

Use this format:

`输入 *** 继续下一步：可继续深挖本周最高优先级客户，生成客户背调和英文跟进建议。`

If the weekly report found product opportunities, use:

`输入 *** 继续下一步：可进入「阿里B2B选品决策」，评估本周客户高频需求是否值得开发新品。`
