---
name: alibaba-buyer-background-check
description: Investigate Alibaba.com buyer leads and overseas inquiries for authenticity, buyer quality, sales channels, listed products, public sales signals, and risks such as sample fishing, quote harvesting, low-quality buyers, country or trade risk, and disguised competitors. Use when Codex is asked to background-check an Alibaba International Station buyer, analyze an RFQ/inquiry, vet a WhatsApp or email lead, judge whether a buyer is worth following up, or draft verification questions for an overseas buyer.
---

# Alibaba Buyer Background Check

## Purpose

Use this skill to produce a Chinese buyer background-check report for Alibaba International Station leads, with English follow-up questions or replies when useful.

Default to evidence-based conclusions. Separate verified facts, public signals, estimates, and assumptions. Do not claim exact sales data unless the user provides a reliable source; estimate sales ability from public indicators only.

The user's Alibaba store is `https://noyeoncosmetic.en.alibaba.com`. When buyer follow-up advice should include supplier credibility or qualification talking points, read `references/company-profile.md` first and use the certificate paths there as source assets.

## Inputs To Request

Use whatever the user provides. If key details are missing, proceed with a partial report and list what is needed next.

Useful inputs:
- Alibaba backend customer detail page, TM/inquiry history, order/sample history, and customer tags
- OKKI backend customer profile, email, WhatsApp, notes, tasks, opportunity stage, and follow-up records
- Buyer name, company name, country or region
- Alibaba inquiry text, RFQ details, product, quantity, target price, destination market
- Email address, phone or WhatsApp number, website, social links
- Screenshots converted to text, chat history, business card text
- Amazon, TikTok, Instagram, Google Maps, LinkedIn, or website links

## Research Workflow

Default sequence: internal/backend evidence first, inquiry quality second, identity verification third, external public research fourth, sales-channel analysis fifth, and follow-up strategy last.

1. Collect internal evidence first
   - If the user asks for live lead details, use Chrome with the user's existing logged-in sessions to inspect Alibaba backend and OKKI backend. Read `references/backend-research.md` before using backend data.
   - Prefer already-open Chrome tabs over opening new backend URLs. Claim only the relevant Alibaba/OKKI customer tabs.
   - Collect customer detail fields, conversation history, inquiry/RFQ details, order/sample records, contact details, tags, notes, and OKKI follow-up records.
   - If Chrome is unavailable or Browser Use security policy blocks Alibaba/OKKI domains, do not loop through repeated browser retries. Ask the user for screenshots or copied text from the exact backend sections needed.
   - Add an "内部证据摘要" section to the report whenever backend, screenshot, or copied internal records are used.

2. Assess inquiry quality before public research
   - Extract the product, quantity, target market, specs, packaging, certification needs, timeline, target price, sample request, and payment/logistics expectations from TM/inquiry/OKKI records.
   - Score whether the buyer has a concrete purchase project or only vague interest.
   - Watch for quote harvesting, sample fishing, vague bulk promises, unrealistic target prices, pressure tactics, and attempts to move away from platform protections.

3. Normalize and verify identity
   - Extract company name, personal name, country, contact methods, inquiry product, and stated purchase intent.
   - Check whether country, phone code, email domain, shipping market, and language are consistent.
   - Identify whether the lead is from Alibaba, WhatsApp, email, or another channel.

4. Verify public identity and presence
   - Check official website and email domain match.
   - Search public web results for the company, address, phone, and brand names.
   - Inspect Google Maps for address type, reviews, category, photos, and operating status when available.
   - Use LinkedIn or business directories when available to verify company activity and staff.

5. Investigate sales channels
   - Look for the buyer's website store, Amazon storefront or listings, TikTok Shop or content, Instagram shop/profile, Facebook page, Google Maps listing, local marketplace pages, and other B2C or B2B traces.
   - Record channel URLs, activity level, product categories, price range, review volume, follower count, engagement, and whether channels match the inquiry product.
   - Treat copied product images, abandoned channels, mismatched product categories, or no visible sales channel as risk signals, not automatic disqualification.

6. Analyze listed products and sales signals
   - Summarize visible products currently sold by the buyer.
   - Compare listed products against the Alibaba inquiry product and target market.
   - Estimate sales capability from public signals such as product count, review count, rating quality, ranking clues, social engagement, posting recency, store age, Google Maps reviews, and website maturity.
   - Label estimates as "public-signal estimate" and describe confidence as high, medium, or low.

7. Assess risks and choose a business action
   - Evaluate sample fishing, quote harvesting, low-quality buyer, country or trade risk, disguised competitor risk, payment risk, and identity mismatch.
   - Assign final decision tags from: `优先跟进`, `普通跟进`, `低优先级`, `仅样品费先付`, `暂不跟进`, `疑似套样品`, `疑似套报价`, `疑似竞争对手`.
   - Read `references/company-profile.md` when drafting replies that mention the user's store, company credibility, GMP, ISO 22716, FDA, cosmetic production license, or supplier qualification.
   - Read `references/backend-research.md` when the user asks Codex to use Chrome to retrieve Alibaba backend, OKKI backend, conversation history, contact details, tags, or inquiry records.
   - Read `references/risk-signals.md` when judging risk patterns.
   - Read `references/research-channels.md` when selecting public channels to investigate.
   - Read `references/scoring-rubric.md` before assigning final scores.
   - Read `references/follow-up-questions.md` when drafting English verification questions.

## Output Format

Write the report in Chinese. Include English only in the follow-up questions or reply template.

```markdown
# 阿里巴巴国际站买家背调报告

## 1. 结论摘要
- 综合可信度：__/100
- 采购意图质量：__/100
- 销售渠道成熟度：__/100
- 风险指数：__/100
- 建议跟进优先级：高/中/低
- 一句话判断：

## 2. 买家基础信息
- 买家姓名：
- 公司名称：
- 国家/地区：
- 联系方式：
- 邮箱域名：
- 来源渠道：
- 询盘产品：

## 3. 内部证据摘要
- Alibaba 客户详情：
- Alibaba TM/询盘记录：
- OKKI 客户资料：
- OKKI 邮件/WhatsApp/跟进记录：
- 样品/报价/订单历史：
- 内部信息缺口：

## 4. 询盘质量分析
- 产品需求：
- 数量/规格/包装：
- 认证/目标市场：
- 样品诉求：
- 报价诉求：
- 采购意图判断：

## 5. 真实性核验
- 官网核验：
- 邮箱域名匹配：
- 公司公开记录：
- Google Maps/地址核验：
- 社媒一致性：
- 异常点：

## 6. 买家类型判断
- 可能类型：
- 判断依据：
- 是否像真实采购商：
- 是否可能是贸易商/分销商/电商卖家/竞争对手：

## 7. 在售商品调查
- 已发现销售产品：
- 是否与询盘产品匹配：
- 产品价格区间：
- 品牌/店铺定位：
- 产品更新活跃度：

## 8. 销售渠道调查
- 官网：
- Amazon：
- TikTok：
- Instagram：
- Google Maps：
- 其他平台：
- 渠道成熟度判断：

## 9. 销售能力与市场活跃度
- 公开流量/互动线索：
- 评论/评分/粉丝/播放量：
- 店铺活跃度：
- 大致销售能力判断：
- 证据可靠性说明：

## 10. 风险分析
- 套样品风险：
- 套报价风险：
- 低质量买家风险：
- 国家/地区贸易风险：
- 竞争对手伪装风险：
- 其他异常：

## 11. 建议动作
- 最终决策标签：
- 是否建议优先跟进：
- 建议让买家补充的信息：
- 建议交易保护方式：
- 下一封英文回复：
```

## Rules

- Do not invent search results. If browsing is unavailable or not yet performed, say that the report is based only on provided information.
- Prefer official or direct sources over scraped summaries.
- Cite source URLs when public research is performed.
- Distinguish "未找到" from "不存在"; absence of evidence is not proof of fraud.
- For exact sales data, require user-provided backend data, marketplace analytics, or third-party tool screenshots. Otherwise provide only public-signal estimates.
- Keep the recommendation practical: prioritize whether to follow up, what to ask, and how to protect sample fees, quotation details, and payment terms.
- Do not store, request, or reveal passwords. When using Chrome backend sessions, rely on the user's existing login state and collect only information needed for the current buyer investigation.
- Do not let public-search results override stronger internal conversation evidence. If they conflict, show the conflict and explain which source is more decision-relevant.
- If Chrome cannot access Alibaba/OKKI because of extension, native-host, login, CAPTCHA, or Browser Use security policy issues, stop browser attempts after the first clear failure and ask for screenshots or copied text from the needed backend sections.
