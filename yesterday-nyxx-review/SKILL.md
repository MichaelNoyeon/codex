---
name: yesterday-nyxx-review
description: Generate NYXX daily business-opportunity review reports from Alibaba message-center and OKKI CRM context. Use when the user asks for 昨日复盘, 昨日询盘审计, 复盘某业务员昨日客户, NYXX team daily review, inquiry analysis, customer ownership audit, key-customer profiling, or sales follow-up scripts based on yesterday's Alibaba/OKKI activity.
---

# Yesterday NYXX Review

Use this skill to run the NYXX team's daily review workflow: inspect yesterday's Alibaba inquiry and TM activity, cross-check OKKI ownership, summarize new customer conversations, profile the best private-domain leads, diagnose deal blockers, and produce a Word-ready daily report.

## First Response

If the user has not supplied exported data, ask for the salesperson name and store name if missing, then open or direct them to:

- Alibaba message center: https://message.alibaba.com/
- OKKI CRM: https://crm.xiaoman.cn/

Tell the user to finish QR-code or account login, then report back. If browser automation is available, open both pages for them. If authenticated access is unavailable, ask the user to export or paste the relevant Alibaba conversations and OKKI customer ownership records for yesterday.

Interpret "yesterday" using the user's timezone and state the exact date range in the report.

## Data To Gather

Collect these inputs before writing the final report:

- Salesperson, store, and target date.
- All customers active yesterday in Alibaba/TM.
- Which customers were newly added or first-inquiry customers yesterday.
- Raw buyer-salesperson conversation text for each new or important customer.
- OKKI customer record, current owner, ownership type, and last communication time by owner.
- Private-domain status for the current salesperson.
- Product requested, target quantity, parameters/specs, price feedback, delivery region, timeline, and negotiation blockers.

Remove all system-generated messages, automatic greetings, bot replies, repeated templates, and platform notices before summarizing conversations.

## Workflow

1. Build a clean activity inventory for yesterday.
2. Separate customers into new inquiries, existing private-domain follow-ups, and public-sea/colleague-owned customers.
3. Create the new-customer summary table with buyer name, country, cleaned key information, and initial intent rating.
4. Pick the 3-5 highest-value private-domain customers for deep analysis. Do not deep-audit public-sea or colleague-owned customers.
5. Research each selected buyer's company, brand, website, marketplace store, SNS presence, scale, and positioning. Use web search when needed and keep useful source URLs for the report.
6. Evaluate each selected buyer in six dimensions: real demand, regional fit, product-category advantage, brand backing, MOQ/order standard, and price acceptance.
7. Diagnose blockers and generate three directly sendable follow-up scripts for each key customer: consultant style, partner style, and conversion style.
8. List public-sea and colleague-owned customers separately with current OKKI owner and that owner's last communication time.
9. Produce a Word-ready report. If creating a `.docx`, use the workspace document dependencies available in Codex and preserve table structure.

## Output Standard

Use the report structure in `references/report-template.md`. Keep the report practical and manager-ready:

- Prefer concrete buyer facts over generic sales advice.
- Preserve the cleaned conversation essence, especially product, specs, quantity, timeline, pain point, and objection.
- Write six-dimension evaluations as paragraphs or specific bullet statements, never only scores or labels.
- Make scripts complete enough for a salesperson to copy and send without rewriting.
- Mark actions as P0 for urgent conversion risks and P1 for planned follow-up.
- Cite web research sources with URLs when external buyer background research is used.

## Ownership Rule

Only perform deep customer profiling and negotiation advice for the current salesperson's private-domain customers. For public-sea customers or colleague-owned customers, provide only the audit list unless the user explicitly confirms they have permission to analyze them.

## Quick Prompts

- `执行昨日复盘，业务员姓名：Rebecca，店铺：寻星店铺。`
- `用 $yesterday-nyxx-review 复盘 Amy 昨天的新增询盘和重点客户。`
- `昨日询盘审计：请基于我导出的阿里对话和 OKKI 归属表生成 Word 日报。`
