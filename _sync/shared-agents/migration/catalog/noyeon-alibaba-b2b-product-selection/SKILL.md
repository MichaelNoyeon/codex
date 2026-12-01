---
name: noyeon-alibaba-b2b-product-selection
description: Use this skill to evaluate whether a cosmetic product, ingredient trend, category, or market opportunity is worth developing, sampling, listing, or promoting on Alibaba International Station for Noyeon B2B OEM/ODM cosmetics. Trigger for Alibaba B2B product selection, new product decision, cosmetic opportunity scoring, trend-to-product analysis, factory-fit evaluation, MOQ and margin risk, compliance screening, competitor/VOC review, A/B/C/D grading, and launch recommendation tasks. Default to Quick Mode unless the user asks for a full staged project.
---

# 阿里B2B选品决策

## Official Rule Baseline

涉及国际站选品、发品策略或商品成长建议时，先读取 `D:\CODEX\knowledge\alibaba-official-rules-2026\official-rules.md`。不得以重复铺货或关键词堆砌作为选品发布策略；动态优品与商品成长规则以当前后台为准。

## Skill Purpose

Use this skill to decide whether a cosmetic product idea is worth developing, sampling, listing, or promoting on Alibaba International Station for Noyeon.

This skill is for product decision-making before listing optimization. It should answer:
- Should we do this product?
- Is it suitable for Alibaba B2B buyers?
- Does it match Noyeon's factory/OEM/ODM capability?
- Can it generate qualified inquiries?
- What are the main risks and next steps?

For confirmed products that need title, keyword, detail-page structure, Accio/AI sourcing exposure, or image planning, use `noyeon-accio-product-publishing`.

For copy-ready HTML, use `icbu-beauty-detail-page`.

For Alibaba rule compliance audit, use `alibaba-detail-page-rules`.

## Default Mode

Default to **Quick Mode** unless the user explicitly asks for a full project, staged research, JSON reports, scripts, or complete product opportunity report.

## Mode A: Quick Mode

Use Quick Mode for daily fast product decisions.

Do not:
- Create project folders.
- Run scripts.
- Generate JSON files.
- Read all references.
- Browse the web unless the user asks for latest market/trend/competitor validation.

Use only user-provided facts and the minimum necessary context.

Useful inputs:
- Product name or category.
- Main ingredients.
- Product format.
- Target country/market.
- Target buyer.
- Reference competitor or trend.
- Noyeon existing formula/package capability.
- MOQ, cost, or price assumptions if available.
- Product photos or sample ideas.

If information is incomplete, give a provisional decision and list `需要补充资料`.

### Quick Mode Output

```markdown
# 阿里B2B选品快速判断

## 1. 结论
- 产品等级：A / B / C / D
- 是否建议推进：
- 是否适合上阿里：
- 一句话判断：

## 2. 判断理由
- 市场机会：
- B2B 买家需求：
- Noyeon 工厂适配：
- OEM/ODM 转化潜力：
- 差异化空间：
- 素材表达难度：

## 3. 主要风险
- 合规风险：
- 竞争风险：
- 利润/MOQ 风险：
- 配方/供应链风险：
- 图片与内容表达风险：

## 4. 建议动作
- 立即推进：
- 需要补充资料：
- 暂缓原因：
- 下一步建议：

## 5. 后续可衔接 Skill
- 曝光与详情页优化：
- HTML 生成：
- 规则审计：
- 图片 Prompt：
```

## Mode B: Project Mode

Use Project Mode only when the user asks for a full staged selection project, complete opportunity research, or files.

Project Mode can:
- Create project folders.
- Use scripts.
- Generate JSON reports.
- Use schemas.
- Read selected references.
- Perform staged trend, competitor, VOC, formula, compliance, MOQ, and margin analysis.

Default project root may be the user's Desktop `Accio_Selection`, unless the user specifies another output path.

## Core Decision Framework

Evaluate each opportunity across five dimensions:
- Market opportunity.
- Competitive differentiation.
- Profit and execution feasibility.
- Noyeon factory/store fit.
- Visual/content expressiveness.

Grade:
- A: Strong fit, worth prioritizing for development/listing.
- B: Worth testing, needs more data or positioning.
- C: Low priority, only do if easy to execute.
- D: Not recommended now.

Do not rate a product A if it has major unresolved compliance, IP, authenticity, production, or margin risks.

## B2B Selection Principles

Select for B2B procurement logic, not retail impulse logic.

Prioritize products with:
- Clear private-label demand.
- OEM/ODM customization potential.
- Packaging customization potential.
- Reasonable MOQ and repeat-order potential.
- Safe cosmetic claims.
- Strong visual explainability.
- Fit with Noyeon's current product lines, formulas, packaging, factory proof, and target markets.
- Search demand from brand owners, distributors, wholesalers, Amazon sellers, TikTok sellers, salons, or startup beauty brands.

Avoid or downgrade products with:
- Medical, therapeutic, drug, hormone, supplement, or aesthetic medicine positioning.
- Heavy regulatory uncertainty.
- Strong third-party IP dependency.
- Unrealistic cost or MOQ.
- Weak visual differentiation.
- High competition but no clear OEM/ODM angle.
- Claims that cannot be safely expressed on Alibaba.

## Inputs To Consider

Use what is available. Do not force all fields.

Important inputs:
- Product category.
- Ingredient or formula direction.
- Target market.
- Target buyer.
- Current Noyeon capability.
- MOQ and sample feasibility.
- Packaging availability.
- Competitor examples.
- Public trend or customer demand signals.
- Compliance concerns.
- Product photos or visual references.

Separate:
- Verified facts.
- Analysis assumptions.
- Data gaps.

## Project Mode Stages

Default to one stage at a time. Do not automatically run all stages unless the user says `直接完整输出` or explicitly authorizes continuous execution.

1. Project definition and input cleanup.
2. Trend and signal screening.
3. Competitor and VOC deep dive.
4. Formula and compliance screening.
5. Factory capability, MOQ, cost, and margin review.
6. Five-dimension scoring and decision.
7. Creative brief only for confirmed products.

Original detailed workflow references:
- `references/workflow.md`
- `references/role-guidelines.md`
- `references/scoring-rules.md`
- `references/compliance-rules.md`
- `references/visual-rules.md`

Read only the reference needed for the current stage.

## Project Scripts

Use scripts only in Project Mode.

Initialize a project:

```powershell
python scripts/initialize_project.py --name "项目名称" --market "目标市场" --buyer "目标买家" --mode standard
```

Calculate score:

```powershell
python scripts/calculate_decision_score.py --input path\to\score_input.json --output path\to\decision_report.json
```

Validate reports:

```powershell
python scripts/validate_reports.py path\to\project
```

If validation fails, fix fields and types. Do not invent facts to pass validation.

## Token Saving Rules

- Default to Quick Mode.
- Read only files, images, pages, or references needed for the current task.
- Do not scan folders unless the user asks.
- Do not read all references by default.
- Do not browse unless latest market, trend, competitor, regulation, or platform data is needed.
- For Project Mode, execute one stage at a time unless the user authorizes multiple stages.
- After each stage, summarize completed work, key findings, generated files, data gaps, and next minimal context.

## Confirmation Rules

Ask for confirmation before:
- Moving from Quick Mode to Project Mode.
- Creating folders or report files.
- Running scripts.
- Browsing broad market/competitor sources.
- Generating images.
- Preparing actual Alibaba listing content.
- Opening Alibaba, OKKI, or other logged-in backend systems.

Never publish products, send messages, write to backend systems, or modify customer/product records.

## Final Response

For Quick Mode, keep the answer compact and decision-focused.

For Project Mode, report:
- Final grade and total score.
- Whether to proceed.
- Three core reasons.
- Biggest risk and data gaps.
- Recommended next step.
- Generated file paths.

## Continuation Prompt Rule

At the end of the output, add a short continuation prompt so the user can chain the next skill.

Use this format:

`输入 *** 继续下一步：可进入「阿里曝光&Accio推荐优化」，为确认推进的产品生成标题、关键词、详情页结构和图片优化建议。`

If the product is not recommended, change the next step to:

`输入 *** 继续下一步：可继续筛选下一个产品方向，或补充数据后重新评分。`
