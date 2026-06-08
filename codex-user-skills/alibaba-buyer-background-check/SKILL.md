---
name: alibaba-buyer-background-check
description: Use this skill when analyzing Alibaba International Station cosmetic B2B inquiries, checking buyer background, judging buyer quality, reviewing OKKI customer status, preparing English reply drafts, and deciding follow-up priority for OEM/ODM cosmetic leads. Trigger for Alibaba inquiry, RFQ, TM lead, WhatsApp lead, email lead, OKKI customer check, buyer research, lead scoring, sample fishing risk, quote harvesting risk, and follow-up suggestion tasks.
---

# 客户背调&回复建议

## Skill Purpose

Use this skill to help Noyeon evaluate B2B cosmetic OEM/ODM leads from Alibaba, RFQ, TM, WhatsApp, email, or OKKI, then produce a practical Chinese lead judgment report with an English reply draft.

Default to evidence-based conclusions. Separate verified facts, public signals, estimates, and assumptions. Do not claim exact sales data unless the user provides reliable backend, marketplace analytics, or third-party tool evidence.

The user's Alibaba store is `https://noyeoncosmetic.en.alibaba.com`. When follow-up advice should mention supplier credibility, factory capability, GMP, ISO 22716, FDA, cosmetic production license, certificates, MOQ, or sample policy, read the relevant reference file first.

## When To Use

Use this skill when the user asks to:
- Analyze an Alibaba International Station inquiry, RFQ, or TM lead.
- Vet a WhatsApp or email lead.
- Check whether a buyer is worth following up.
- Research buyer authenticity, company background, sales channels, or public signals.
- Judge sample fishing, quote harvesting, low-quality buyer, payment risk, or disguised competitor risk.
- Check OKKI customer status or ownership.
- Draft English follow-up questions or reply suggestions.

## Default Mode

Default to **Quick Mode** unless the user explicitly asks for **Execution Mode** or live Alibaba/OKKI backend checking.

If the requested action involves backend writing, sending, saving, deleting, claiming, transferring, merging, or changing customer ownership, stop and ask for human confirmation.

## Mode A: Quick Mode

Use Quick Mode for daily fast judgment.

Allowed:
- Use only the user's provided inquiry text, screenshots converted to text, copied buyer details, links, or public URLs.
- Read only necessary summary/reference files.
- Produce buyer judgment, risk analysis, English reply draft, and next-step advice.

Do not:
- Open Alibaba, OKKI, Gmail, WhatsApp, or other logged-in backends.
- Send messages or save customer data.
- Load complete customer history, full spreadsheets, or full chat logs unless the user says it is necessary.

Useful references:
- `references/company-profile.md` for Noyeon supplier credibility and qualification talking points.
- `references/risk-signals.md` for sample fishing, quote harvesting, and buyer quality risks.
- `references/scoring-rubric.md` before assigning scores.
- `references/research-channels.md` when choosing public research channels.
- `references/follow-up-questions.md` when drafting English verification questions.

## Mode B: Execution Mode

Use Execution Mode only when the user explicitly asks to inspect Alibaba or OKKI through Chrome.

Before opening or operating backend pages:
1. Output a short execution plan.
2. State which pages/data will be read.
3. Wait for user confirmation if the task may touch backend customer records.

Allowed:
- Use Chrome with the user's existing logged-in sessions to read Alibaba and OKKI pages.
- Prefer already-open relevant tabs before opening new backend pages.
- Collect only fields needed for the current buyer judgment.
- Read `references/backend-research.md` before using backend data.

Forbidden without explicit human confirmation:
- Send / Submit / Claim / Transfer / Delete / Merge / Change Owner / Save / Publish.
- Modify customer profile, notes, tags, tasks, opportunity stage, ownership, quotations, or orders.
- Download broad customer lists unless the user explicitly requests it.

If Chrome cannot access Alibaba or OKKI because of login, CAPTCHA, extension, native-host, page timeout, or permission issues, stop after the first clear failure and ask the user for screenshots or copied text from the needed sections.

## Input Fields

Use whatever the user provides. If key details are missing, proceed with a partial judgment and list the missing information.

Extract only task-relevant fields:
- Customer Name
- Company
- Country / Region
- Email / WhatsApp
- Source Platform
- Inquiry Product
- Quantity
- Customization Need
- Target Market
- Target Price
- Packaging Requirement
- Certification Requirement
- Timeline / Urgency
- Sample Request
- Alibaba visible status
- OKKI visible status

Do not copy full chat logs into the answer. Summarize only the parts that affect buyer quality and follow-up strategy.

## Workflow

### Step 1: Extract Inquiry Facts

Identify product, quantity, formula, packaging, certification, target market, timeline, target price, sample request, logistics, and payment expectations.

Mark missing fields clearly instead of guessing.

### Step 2: Assess Inquiry Quality

Judge whether the buyer has a real purchase project or only vague interest.

Watch for:
- Only asking for lowest price.
- Big quantity claims with no product details.
- Pushing free samples or avoiding sample fee.
- Asking for full formula, supplier list, or excessive technical files too early.
- Unrealistic target price or timeline.
- Attempts to move away from platform/payment protection too quickly.

### Step 3: Normalize Buyer Identity

Check consistency between company name, buyer name, country, phone code, email domain, shipping market, language, website, and social links.

Label the source as Alibaba, RFQ, TM, WhatsApp, email, or other.

### Step 4: Research Buyer Background

Prioritize official/direct evidence:
- Company website.
- Email domain.
- Google search results.
- Google Maps.
- LinkedIn or business directories.
- Amazon, TikTok, Instagram, Facebook, local marketplace, or online store.

Record source URLs when public research is performed.

Classify buyer type when evidence supports it:
- Brand owner.
- Distributor / wholesaler.
- Amazon or TikTok seller.
- Salon / spa / beauty service provider.
- Startup brand.
- Trader.
- Possible competitor.
- Unknown.

### Step 5: Check OKKI Status

If OKKI evidence is available, classify:
- Private-domain customer.
- Public-sea customer.
- Colleague-owned customer.
- New customer.
- Duplicate customer.
- Not found.

If OKKI evidence is not available, write `待 OKKI 确认`. Do not infer ownership from Alibaba labels alone.

### Step 6: Score The Lead

Use `references/scoring-rubric.md` before assigning final scores when scoring matters.

Score these dimensions from 0 to 100:
- Product fit.
- Purchase intent.
- Order potential.
- Brand/channel maturity.
- Communication completeness.
- Risk level.
- Follow-up priority.

Give a final customer grade:
- A: High priority, concrete demand, low/controlled risk.
- B: Worth following, needs qualification.
- C: Low priority, unclear demand or weak public signals.
- D: High risk or not worth active follow-up.

### Step 7: Recommend Follow-Up Strategy

Keep advice practical for B2B cosmetic OEM/ODM sales:
- Recommended product direction.
- What to ask next.
- Whether to request sample fee, packaging details, target market, certification needs, or order plan.
- How to protect quotation, sample cost, formula details, payment terms, and platform transaction safety.
- English reply draft that can be reviewed by a human before sending.

## Output Format

Write mainly in Chinese. Use English only for the buyer-facing reply draft or questions.

```markdown
# 客户背调&回复建议

## 1. 结论摘要
- 客户等级：A / B / C / D
- 是否值得优先跟进：
- 一句话判断：
- 当前判断依据：
- 需要人工确认：

## 2. 询盘关键信息
- 客户/公司：
- 国家/地区：
- 来源平台：
- 询盘产品：
- 数量：
- 定制需求：
- 目标市场：
- 时间节点：
- 缺失信息：

## 3. 询盘质量判断
- 采购意向：
- 产品匹配度：
- 沟通完整度：
- 报价/样品风险：

## 4. 买家背景摘要
- 已验证事实：
- 公开信号：
- 可能买家类型：
- 销售渠道成熟度：
- 信息缺口：

## 5. OKKI 状态
- 当前状态：
- 归属判断：
- 是否重复客户：
- 后台信息缺口：

## 6. 风险点
- 样品风险：
- 套报价风险：
- 低质量买家风险：
- 竞争对手风险：
- 支付/交易风险：

## 7. 推荐跟进策略
- 推荐产品方向：
- 下一步要问的问题：
- 报价/样品保护建议：
- 跟进优先级：

## 8. 英文回复草稿
...

## 9. 下一步动作
- 销售应该做什么：
- 需要客户补充什么：
- 是否需要打开 Alibaba/OKKI 核实：
```

## Token Saving Rules

- Read summary/reference files before full files.
- Do not load full customer histories by default.
- Do not paste full webpages, full spreadsheets, or full chat logs into context.
- Process one customer at a time unless the user asks for batch work.
- If more than 3 customers, more than 5 webpages, more than 1 spreadsheet, or more than 20 minutes of work are involved, create a stage summary before continuing.
- Extract only fields relevant to buyer quality, risk, product fit, and follow-up.

## Human Confirmation Rules

Always wait for human confirmation before:
- Sending Alibaba, OKKI, Gmail, WhatsApp, or platform messages.
- Saving or editing customer records.
- Claiming public-sea customers.
- Changing ownership, tags, opportunity stage, tasks, or notes.
- Creating formal quotations or orders.
- Publishing, submitting, deleting, merging, transferring, or bulk-modifying anything.

## Logging Rule

When the task is complete and a local project log exists, append a brief summary to `logs/inquiry-summary.md` or `logs/latest-task-summary.md`.

Log format:
- Date:
- Customer:
- Country:
- Product:
- Customer grade:
- Recommended action:
- Human confirmation needed:

If no project log path exists, include the same summary in the final answer and say that no local log was found.

## Evidence Rules

- Do not invent search results.
- Cite source URLs when public research is performed.
- Prefer official websites and direct public profiles over scraped summaries.
- Treat "not found" as lack of evidence, not proof of fraud.
- Do not let weak public search results override stronger Alibaba/OKKI conversation evidence.
- Keep medical, therapeutic, and absolute cosmetic claims out of buyer-facing reply drafts.

## Continuation Prompt Rule

At the end of the output, add a short continuation prompt so the user can chain the next step.

Use this format:

`输入 *** 继续下一步：可继续生成更精简的英文跟进话术，或进入 OKKI/Alibaba 只读核实客户状态。`

If the customer is low quality or high risk, use:

`输入 *** 继续下一步：可生成礼貌降级回复，或把该客户加入低优先级跟进清单。`
