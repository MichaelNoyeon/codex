---
name: alibaba-detail-page-rules
description: Use this skill to audit Alibaba.com International Station product detail pages, listing content, structured-detail completeness, cosmetics compliance, category qualification risk, certification wording, intellectual property risk, image text risk, and marketing claim safety for B2B OEM/ODM cosmetic sellers. Trigger when the user asks to check whether an Alibaba detail page, title, product attributes, images, HTML, or cosmetic listing copy is compliant or risky. Use official Alibaba rule sources for strict current-rule verification.
---

# 阿里详情页规则审计

## Skill Purpose

Use this skill to audit Alibaba International Station product listings and detail-page content for rule, compliance, and buyer-trust risks.

This skill reviews and gives correction suggestions. It does not generate the full product exposure strategy, does not create image prompts, and does not operate Alibaba backend pages.

For product exposure, Accio/AI sourcing optimization, titles, keywords, and image planning, use `noyeon-accio-product-publishing`.

For copy-ready HTML generation, use `icbu-beauty-detail-page`.

## When To Use

Use this skill when the user asks to:
- Check whether Alibaba detail page content is compliant.
- Audit a product title, attributes, selling points, image text, or HTML.
- Review cosmetics claims for medical, therapeutic, absolute, or risky wording.
- Check category qualification risk for skincare, makeup, perfume, beauty equipment, aesthetic medicine, or supplements.
- Review certification wording such as FDA, GMP, ISO, MSDS, COA, CPSR, CPNP, CE, organic, vegan, halal, or cruelty-free.
- Check intellectual property risks in images, packaging, logos, brand examples, or comparison wording.
- Summarize or update Alibaba listing/detail-page rules.

## Modes

### Quick Mode

Use Quick Mode for daily practical review.

Allowed:
- Read the user's provided title, attributes, copy, image text, HTML, screenshots converted to text, or product brief.
- Read `references/rules-summary.md` as the local baseline.
- Output risk level, risky phrases, and safer replacement suggestions.

Do not claim that the result is based on the latest Alibaba policy unless official sources were checked in this task.

### Full Verification Mode

Use Full Verification Mode when the user asks for latest rules, strict compliance, official verification, or rule update.

Required:
1. Open or search official Alibaba source URLs listed in `references/rules-summary.md`.
2. Check Alibaba Rule Center and structured-detail guidance when accessible.
3. Record source URL, check date, rule title, and practical impact.
4. If official pages are inaccessible, state that current-rule verification is blocked and provide only baseline guidance.

Do not update `references/rules-summary.md` unless the user explicitly asks to update the rule library.

## Reference Use

执行前必须先读取 `D:\CODEX\knowledge\alibaba-official-rules-2026\official-rules.md`，将其作为本地官方商品规则基准。

Read `references/rules-summary.md` when auditing.

如果两者冲突，以官方商品规则基准为准；涉及动态规则时继续核对当前官方后台或规则中心。

Treat it as a working baseline, not final authority for strict legal or platform-rule decisions.

For high-risk categories, current official source verification is required before giving firm advice.

## Audit Workflow

### Step 1: Classify Product And Category

Classify the product:
- Skincare.
- Makeup.
- Perfume / fragrance.
- Beauty equipment.
- Aesthetic medicine.
- Supplement / health care product.
- Other.

Flag non-ordinary cosmetic categories such as aesthetic medicine, beauty devices, supplements, ingestible products, hormone-related products, or therapeutic products.

### Step 2: Check Category Qualification Risk

For China mainland suppliers, cosmetics categories may require valid cosmetics production license or trading authorization/procurement proof depending on seller type and category.

Flag when the product may require:
- Cosmetics production license.
- Category qualification access.
- Self-declaration.
- Authorization or procurement proof.
- Medical device qualification.
- Health food / supplement qualification.

### Step 3: Check Claim Risk

Review title, bullets, detail page, image text, FAQ, and HTML for:
- Medical or disease-treatment claims.
- Drug or therapeutic claims.
- Guaranteed or absolute claims.
- Fake or unsupported certificate claims.
- Unsupported market data or test results.
- Before/after or effect comparison claims without evidence.
- Whitening, bleaching, melasma, acne, scar, infection, hormone, pain, inflammation, or permanent-result claims.

### Step 4: Check Certification And Evidence Wording

Audit wording for:
- FDA.
- GMP / GMPC.
- ISO 22716 / ISO 9001.
- MSDS / SDS.
- COA.
- CPSR / CPNP.
- CE.
- Organic / vegan / halal / cruelty-free.
- Dermatologist tested.

Use support-safe wording unless proof and scope are confirmed:
- `Available upon request`.
- `Testing documents available`.
- `MSDS/COA support`.
- `ISO 22716 factory management support`.
- `QC inspection support`.
- `Audit support`.

Avoid unsupported `Approved`, `Certified`, `Verified`, or certification-logo use.

### Step 5: Check Intellectual Property Risk

Look for:
- Third-party trademarks or logos.
- Celebrity images.
- Sports event marks.
- Brand packaging lookalikes.
- `Same as`, `dupe`, `inspired by`, or comparison claims tied to famous brands.
- Unauthorized buyer brand examples.
- Copyrighted photos.
- Certification marks/logos without authorization.

### Step 6: Check Structured Detail Completeness

Review whether the listing includes or plans:
- Product selling points.
- Product images.
- Product video when available.
- Product details and attributes.
- Company description.
- Company/factory images.
- Packaging and delivery.
- FAQ.
- OEM/ODM customization workflow.
- MOQ/sample/lead time.
- QC and document support.

### Step 7: Give Practical Fixes

For each issue, provide:
- Original expression.
- Risk type.
- Why it is risky.
- Safer replacement.
- Whether proof or human confirmation is needed.

## Output Format

```markdown
# 阿里详情页规则审计

## 1. 审计结论
- 风险等级：低 / 中 / 高
- 是否建议直接使用：
- 主要问题：
- 需要人工确认：

## 2. 类目与资质风险
- 产品类目：
- 是否属于普通化妆品：
- 是否涉及高风险类目：
- 需要确认的资质：

## 3. 文案风险
| 原表达 | 风险类型 | 修改建议 |
|---|---|---|

## 4. 证书/检测表达风险
- FDA：
- GMP / GMPC / ISO：
- MSDS / COA：
- Organic / Vegan / Halal / Cruelty-free：
- 建议表达：

## 5. 图片与知识产权风险
- 第三方品牌：
- 认证 logo：
- 名人/商标/包装相似：
- 前后对比图：
- 建议修改：

## 6. 结构化商详完整度
- 产品卖点：
- 产品图片：
- 视频：
- 公司介绍：
- 包装/交付：
- FAQ：
- 缺失模块：

## 7. 修改后安全文案
- 标题建议：
- 功效表达建议：
- 证书表达建议：
- FAQ 建议：

## 8. 官方规则核对
- 模式：Quick Mode / Full Verification Mode
- 是否联网核对：
- 核对日期：
- 来源链接：
- 不确定项：
```

## Cosmetic Claim Rules

Avoid unless legally reviewed and supported:
- Cure.
- Treat.
- Therapeutic.
- Medical grade.
- Disease claims.
- Acne treatment.
- Eczema treatment.
- Psoriasis treatment.
- Wound healing.
- Anti-inflammatory treatment.
- Hyperpigmentation treatment.
- Remove dark spots.
- Remove melasma.
- Permanent whitening.
- Bleaching.
- Guaranteed results.
- 100% safe.
- No side effects.
- FDA approved cosmetics.

Prefer:
- Daily care.
- Moisturizing.
- Hydrating.
- Refreshing.
- Smooth skin feel.
- Even-looking skin tone.
- Brightening-looking.
- Radiance care.
- Skin conditioning.
- Helps improve the look of dull skin.
- Private label available.
- Custom formula / fragrance / packaging.
- Samples available.
- Testing documents available on request.

## Final Rules

- Output in Chinese unless the user asks otherwise.
- Use English only for safer replacement copy when the content is buyer-facing.
- Separate verified facts from assumptions.
- Do not invent official rules.
- Do not overstate certainty when only local baseline rules were used.
- For strict compliance, browse official Alibaba sources and cite source URLs.

## Continuation Prompt Rule

At the end of the audit output, add a short continuation prompt so the user can chain the next skill.

Use this format:

`输入 *** 继续下一步：可进入「阿里详情页HTML生成」，把已修正的安全文案转成可复制的英文详情页 HTML。`

If the audit finds high-risk issues, use:

`输入 *** 继续下一步：可先根据审计建议修正文案，再重新做一次规则审计。`
