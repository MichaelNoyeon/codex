---
name: icbu-beauty-detail-page
description: Use this skill to generate Alibaba International Station compatible English HTML detail pages for Noyeon B2B cosmetic OEM/ODM products. Trigger when the user asks for Alibaba detail page HTML, inline-CSS product detail page code, ICBU beauty product HTML, copy-ready Alibaba HTML, or converting confirmed product content into an English B2B detail page. This skill does not optimize Accio exposure, create image prompts, operate backend pages, upload, save, submit, or publish products.
---

# 阿里详情页HTML生成

## Official Rule Baseline

生成 HTML 前必须读取 `D:\CODEX\knowledge\alibaba-official-rules-2026\official-rules.md`。旧版 HTML 只负责展示，不得替代类目、标题、副标题、属性、SKU、图片和卖点等结构化字段；如与本 Skill 冲突，以官方规则为准。

## Skill Purpose

Use this skill to convert confirmed Noyeon cosmetic OEM/ODM product information into a copy-ready Alibaba International Station English detail page HTML.

This is a focused HTML-generation skill. It should not duplicate the full product exposure, title, keyword, Accio recommendation, or image-prompt workflow. For those tasks, use `noyeon-accio-product-publishing`.

## When To Use

Use this skill when the user asks to:
- Generate Alibaba detail page HTML.
- Create copy-ready inline-CSS HTML for a beauty product page.
- Convert a confirmed product brief into an English ICBU detail page.
- Rewrite a detail page into Alibaba-compatible HTML.
- Produce a B2B OEM/ODM cosmetic product detail page code block.

## What This Skill Does Not Do

Do not:
- Open Alibaba backend.
- Upload, save, submit, publish, or edit live products.
- Generate image files.
- Create the full Accio/AI sourcing optimization report.
- Do broad Alibaba rule research unless the user asks for compliance auditing.

If the user asks for title, keywords, attributes, Accio exposure, or complete image optimization, use `noyeon-accio-product-publishing` first.

If the user asks for strict Alibaba policy verification, use `alibaba-detail-page-rules`.

## Required Inputs

Use the user's provided product facts first:
- Product name.
- Product type.
- Capacity / net content.
- Packaging type.
- Texture / color / scent when relevant.
- Ingredients.
- Safe cosmetic benefits.
- Directions.
- Warning.
- MOQ.
- Sample lead time.
- Bulk lead time.
- OEM/ODM / Private Label options.
- Custom formula / custom packaging options.
- Certificate or testing document support.
- Factory, lab, QC, or image-bank URLs.
- Product image URL.
- Target buyer or target market.

If product image URL is missing, use `[PRODUCT_IMAGE_URL]`.

If factory/lab image URLs are missing, use neutral text sections instead of inventing image URLs.

Mark uncertain facts as `To be confirmed` in a short Chinese note before the HTML. Do not include Chinese inside the final HTML.

## Reference Use

Before creating a full HTML page, read `references/detail-page-rules.md` if it exists.

Use it only for:
- Fixed Noyeon company information.
- Detail page section requirements.
- Factory/lab image-bank conventions.
- HTML style rules.
- Compliance restrictions.

Do not load extra references unless the user asks.

## Workflow

### Step 1: Extract Confirmed Facts

Separate:
- Confirmed product facts.
- Missing fields.
- To be confirmed fields.

Do not invent unsupported ingredients, certifications, factory metrics, clinical data, capacities, prices, or lead times.

### Step 2: Build B2B Detail Page Logic

The page should answer procurement questions:
- What is the product?
- What buyer is it suitable for?
- Can Noyeon customize formula, logo, packaging, and private label?
- What are MOQ, sample time, and bulk lead time?
- What factory, lab, QC, and documentation support is available?
- Why should the buyer inquire?

### Step 3: Write English Detail Page Copy

Use professional B2B English.

Tone:
- Factory direct.
- OEM/ODM.
- Private label.
- Practical procurement.
- Trust-building.
- Clear and concise.

Do not write like a retail consumer advertisement.

### Step 4: Generate Alibaba-Compatible HTML

HTML rules:
- Use inline CSS only.
- Do not use `<style>`.
- Do not use `<script>`.
- Do not use JavaScript.
- Do not use external CSS.
- Do not include phone, email, WhatsApp, QR code, or external contact links.
- Do not include unsupported certification logos.
- Do not include FDA.
- Avoid blue color unless the user explicitly asks.
- Use clean professional colors such as white, cream, gold, bronze, black, dark gray, soft green, or product-matched accents.
- Buyer-facing HTML should be English only.
- Use product image URL or `[PRODUCT_IMAGE_URL]` placeholder.

### Step 5: Compliance Check

Before final output, check:
- No FDA.
- No medical, drug, disease-treatment, cure, therapeutic, or guaranteed-result claims.
- No unsupported `Certified`, `Approved`, or `Verified`.
- No fake market data.
- No Chinese characters inside the final HTML.
- No `<style>` or `<script>` tags.
- Inline CSS only.
- MOQ, sample, lead time, OEM/ODM, QC, and testing support are clear.

## Recommended HTML Section Sequence

Use this sequence unless the user provides a specific structure:
1. Hero Banner.
2. Product Overview.
3. Buyer Use Cases.
4. Formula / Ingredient Highlights.
5. OEM/ODM Customization.
6. Packaging Options.
7. Factory Strength.
8. Quality Control.
9. Certification / Testing Support.
10. MOQ / Sample / Lead Time.
11. FAQ.
12. Inquiry CTA.

## FAQ Rules

Use 6-10 B2B FAQ items depending on product complexity.

Good FAQ topics:
- Private label support.
- Custom formula support.
- Custom packaging.
- MOQ.
- Sample time.
- Bulk lead time.
- Testing documents.
- Label design support.
- Suitable buyers.
- How to start an inquiry.

## Safe Cosmetic Language

Avoid:
- FDA Approved.
- FDA Certified.
- Medical Grade.
- Cure.
- Treat.
- Therapeutic.
- Disease claims.
- Acne treatment.
- Hyperpigmentation treatment.
- Remove dark spots.
- Permanent whitening.
- Guaranteed results.

Prefer:
- Brightening-looking.
- Even-looking skin tone.
- Radiance care.
- Daily care.
- Hydrating.
- Moisturizing.
- Refreshing.
- Smooth skin feel.
- Non-greasy texture.
- Skin conditioning.
- Testing documents available.

## Output Format

If facts are missing, first output a short Chinese note:

```markdown
## To be confirmed
- ...
```

Then output:

`Full HTML Code`

Immediately after that heading, output one complete Alibaba-compatible HTML block.

Hard rules for final HTML output:
- Do not wrap the HTML in Markdown code fences unless the user explicitly asks.
- Do not add explanation after the HTML block.
- Do not add compliance notes after the HTML block.
- The HTML must be the final content in the answer.

## Continuation Prompt Rule

For normal explanations or drafts that do not end with copy-ready HTML, add a continuation prompt at the end:

`输入 *** 继续下一步：可进入「阿里详情页规则审计」，检查这份 HTML 文案是否有规则风险。`

When outputting copy-ready HTML, place the continuation prompt before `Full HTML Code` so the HTML remains the final content.

## Final Internal Check

Before responding, verify:
- The page is B2B OEM/ODM oriented.
- The HTML follows the section sequence.
- All CSS is inline.
- No `<style>` tag.
- No `<script>` tag.
- No FDA.
- No prohibited cosmetic claims.
- No unsupported certification wording.
- No external contact details.
- Product image placeholder or URL is included.
- FAQ is included.
