---
name: noyeon-accio-product-publishing
description: Use this skill when optimizing Noyeon Alibaba International Station product links for Accio, Accio Work, AI sourcing, Alibaba search exposure, and B2B buyer matching. Trigger for Alibaba product exposure optimization, Accio recommendation optimization, AI-readable product listing, B2B cosmetic SEO title, keywords, product attributes, detail page structure, OEM/ODM supplier signals, and complete product image optimization plans. This skill only creates optimization recommendations and local content drafts; it does not upload, publish, edit, save, or operate Alibaba/Accio backend pages.
---

# 阿里曝光&Accio推荐优化

## Official Rule Baseline

执行前必须读取 `D:\CODEX\knowledge\alibaba-official-rules-2026\official-rules.md`。标题、关键词、属性、SKU、图片、卖点和详情建议必须遵守完整商品表达、字段一致性、禁止堆词和避免重复铺货的官方原则；动态规则以当前后台为准。

## Skill Purpose

Use this skill to optimize Noyeon's Alibaba International Station product links so they are easier for Accio, Accio Work, AI sourcing tools, Alibaba search, and B2B buyers to understand, match, and recommend.

This skill does **not** upload to Accio or Alibaba. It produces optimization recommendations and local draft content for the user to manually apply.

The goal is not keyword stuffing. The goal is to make the product, buyer use case, OEM/ODM capability, procurement parameters, factory strength, and quality-control signals clear enough for AI sourcing systems and overseas B2B buyers.

## When To Use

Use this skill when the user asks to:
- Optimize an Alibaba product link for Accio / Accio Work exposure.
- Improve Alibaba product title, keywords, attributes, or detail page structure.
- Make a cosmetic product listing easier for AI sourcing tools to understand.
- Create B2B SEO title and keyword matrix for OEM/ODM cosmetics.
- Strengthen supplier recommendation signals: factory, MOQ, customization, lead time, QC, certificates.
- Produce a complete image optimization plan to send to ChatGPT for separate image generation.
- Review whether an Alibaba product page looks too retail-style and needs B2B conversion improvement.

## Core Optimization Logic

Accio/AI sourcing-friendly pages should answer these questions clearly:
- What product is this?
- Which buyer is it for?
- What OEM/ODM customization can the factory support?
- What MOQ, sample time, lead time, packaging, and certificate support are available?
- Why is this supplier trustworthy?
- Which procurement demand does this product match?

Optimize for semantic clarity, structured product facts, and buyer-fit signals rather than repeating the same keyword.

## Default Mode

Default to **Quick Mode** unless the user asks for a complete optimization package.

Do not open Alibaba, Accio, or backend pages unless the user explicitly asks for read-only review of a public link. Never upload, publish, save, submit, or edit backend content.

## Mode A: Quick Mode

Use Quick Mode for fast diagnosis and improvement ideas.

Inputs can be:
- Existing Alibaba product title.
- Product link or copied page content.
- Product photos.
- Product name, type, ingredients, packaging, MOQ, lead time, or target buyer.

Output:
- Current Accio/AI recommendation friendliness score.
- Main title/keyword/attribute/detail-page gaps.
- Suggested title and keyword matrix.
- Short detail-page improvement direction.
- Quick image improvement direction.
- To be confirmed fields.

## Mode B: Complete Optimization Package

Use this mode when the user wants a full optimization package for one product.

Output:
- Final title and backup titles.
- Keyword matrix.
- Product attribute suggestions.
- Procurement information.
- Detail page structure and copy blocks.
- AI-readable supplier proof sections.
- FAQ and inquiry CTA.
- Complete image optimization plan.
- Copy-ready English image prompts for ChatGPT.
- To be confirmed fields.

This mode still does not operate backend pages. The user will manually modify the Alibaba detail page.

## Required Inputs

Use the user's provided product facts when available:
- Product name.
- Product type.
- Capacity.
- Packaging type.
- Ingredients.
- Texture / color / scent if relevant.
- Safe cosmetic benefits.
- MOQ.
- Sample lead time.
- Bulk lead time.
- OEM / ODM / Private Label options.
- Custom formula / custom packaging options.
- Target market.
- Target buyer.
- Product photos.
- Existing title, keywords, attributes, and detail page content.

Do not invent unsupported ingredients, certifications, clinical results, regulatory approvals, capacities, prices, or lead times.

Mark uncertain facts as `To be confirmed`.

## Recommended References

Read only when needed:
- `references/listing-engines.md` for title, keyword, and listing structure ideas.
- `references/clean-beauty-html.md` when creating Alibaba-safe HTML or detail-page copy.
- `references/detail-image-prompts.md` when creating detailed image prompt structure.
- `references/factory-media-bank.md` when supplier proof, factory, QC, lab, and certificate sections are needed.
- `references/publishing-operations.md` only for local output package conventions, not backend operation.

## Workflow

### Step 1: Extract Product Facts

Separate:
- Confirmed facts.
- Inferred but uncertain information.
- Missing fields.

Keep the real product unchanged. Do not turn a product into a different category just to chase traffic.

### Step 2: Identify B2B Buyer Fit

Classify target buyers:
- Beauty brand owner.
- Distributor / wholesaler.
- Amazon seller.
- TikTok seller.
- Salon / spa.
- Startup beauty brand.
- Private label company.
- Chain retailer or purchasing agent.

Map the product to likely buyer searches and procurement intents.

### Step 3: Score Accio/AI Recommendation Friendliness

Score from 0 to 100:
- Product identity clarity.
- Buyer scenario clarity.
- OEM/ODM signal strength.
- Procurement parameter completeness.
- Factory trust signal strength.
- Attribute/keyword coverage.
- Detail-page conversion logic.
- Image information clarity.

Explain the top 3 gaps.

### Step 4: Optimize Title And Keywords

Generate:
- 8-12 buyer search intents.
- 5 title options.
- 1 final recommended title.
- Core product keywords.
- OEM/ODM keywords.
- Buyer identity keywords.
- Function/scene keywords.
- Procurement decision keywords.

Final title target: 110-128 English characters when possible.

Title style:
- Clear product entity first.
- Include OEM/ODM or Private Label when relevant.
- Include key buyer/search terms naturally.
- Avoid exaggerated retail advertising language.

### Step 5: Optimize Attributes And Procurement Information

Suggest Alibaba-friendly fields:
- Product Type.
- Form / Texture.
- Skin Type or Use Area when relevant.
- Feature using safe cosmetic language.
- Key Ingredients.
- Packaging.
- Capacity.
- MOQ.
- Sample Time.
- Bulk Lead Time.
- OEM/ODM.
- Private Label.
- Custom Formula.
- Custom Packaging.
- Certificate / Testing Support.
- Target Buyer.

Use `To be confirmed` for missing information.

### Step 6: Optimize Detail Page Structure

Use a B2B conversion order:
1. Product Overview.
2. Buyer Use Cases.
3. Why This Product Is Suitable For Private Label.
4. Formula / Ingredient Highlights.
5. OEM/ODM Customization.
6. Packaging Options.
7. Factory Strength.
8. Quality Control.
9. Certification / Testing Support.
10. MOQ / Sample / Lead Time.
11. FAQ.
12. Inquiry CTA.

The detail page should read like a supplier page, not a retail consumer ad.

### Step 7: Create AI-Readable Supplier Signals

Make sure the copy clearly communicates:
- Factory direct supply.
- OEM/ODM support.
- Private label service.
- Custom formula and packaging.
- Low MOQ support if true.
- Sample support.
- Lab testing and quality control.
- Certificate or document support.
- Stable production capacity if provided.
- Suitable buyer types.

### Step 8: Create Complete Image Optimization Plan

This is a required standalone module. The user may send this plan plus product photos to ChatGPT to generate a separate image set.

Produce a full image plan covering style, text, content, layout, and copy-ready prompts.

The image plan must cover both Alibaba main images and detail-page images. It should not generate images directly; it should produce a complete prompt package the user can send to ChatGPT with product photos.

#### 8.1 Overall Visual Style

Specify:
- Visual positioning.
- Color direction.
- Lighting style.
- Background style.
- Composition.
- Product display rules.
- B2B professional feeling.
- What to avoid.

Keep the style aligned with the product category. Use clean, commercial, supplier-oriented visuals rather than retail influencer-style visuals.

Recommended category color directions:
- Turmeric products: warm gold, cream, turmeric yellow, bronze, natural botanical accents.
- Vitamin C products: orange, cream, gold, citrus ingredient cues.
- Niacinamide / body cream / body butter products: soft pink, cream, white, clean moisturizing texture.
- Yoni care products: clean white, soft green, pale pink, hygienic and gentle visual tone.
- Scrub / body glaze products: glossy texture, clean bathroom or studio setting, premium but still B2B.

Use B2B product information collage style when creating Alibaba main-image prompts:
- Large product hero area.
- Top certificate/document support strip when suitable.
- Ingredient or texture panel.
- Factory / lab / QC panel.
- Private Label / OEM panel.
- MOQ / sample / custom packaging panel.
- Clear English text modules with strong readability.

The image should feel like a professional Alibaba supplier visual, not a retail social media poster.

#### 8.1.1 Alibaba Main Image Rules

For main image prompts, default to square `1:1`.

Recommended layout patterns:

**Pattern A: Factory Collage Main Image**
- Left or center-left: large product hero, 45%-60% of the canvas.
- Top: certificate/document support strip.
- Right column: ingredient, texture, or product benefit cards.
- Bottom-left: Private Label / OEM panel.
- Bottom-right: Factory Strength / production line panel.
- Optional badge: B2B Supplier or Factory Direct.

**Pattern B: Product + Factory Split Image**
- Left: large product with relevant ingredient or texture cues.
- Right top: key ingredient or selling-point panel.
- Right middle: texture, usage, or product feature panel.
- Right bottom: cleanroom, lab, QC, or packaging-line panel.
- Bottom band: Private Label / OEM / MOQ / Sample Support.

**Pattern C: Enterprise OEM Main Image**
- Center: product hero.
- Surrounding modules: custom formula, custom logo, packaging options, QC, bulk production.
- Bottom: MOQ and private label conversion panel.

Top certificate/document strip wording should be support-safe unless proof is confirmed:
- GMPC Support
- ISO 22716 Support
- MSDS Support
- COA Support
- QC Inspection
- Audit Support

Use stronger words like `Certified`, `Approved`, or `Verified` only when the user confirms valid proof. Never use FDA.

#### 8.2 Text Rules For Images

Specify:
- Main headline style.
- Subtitle style.
- Selling-point phrase style.
- Font direction.
- Maximum text length per image.
- Words to avoid.
- Alibaba/Accio-friendly expressions.

Prefer short B2B phrases:
- Private Label Available.
- OEM/ODM Custom Formula.
- Custom Packaging.
- Low MOQ Support.
- Factory Direct Supply.
- Sample Available.
- Quality Control.
- Testing Documents Available.
- Suitable for Beauty Brands, Distributors and Online Sellers.

Avoid medical, therapeutic, absolute, or exaggerated claims.

Allowed B2B image text:
- B2B Supplier
- Factory Direct Supply
- Private Label / OEM Available
- Custom Formula & Packaging
- Professional Manufacturing
- Cleanroom Production
- Strict Quality Control
- R&D Support
- Low MOQ Support
- Fast Sample Support
- Export Document Support

Safe cosmetic benefit text:
- Radiance Care
- Brightening-Looking Care
- Smooth Skin Feel
- Hydrating
- Moisturizing
- Pore-Refreshing Cleanse
- Even-Looking Tone Support
- Non-Greasy Texture
- Fast-Absorbing Feel

Avoid:
- Acne treatment
- Banish acne
- Prevent acne outbreaks
- Fade dark spots
- Remove dark spots
- Hyperpigmentation treatment
- Cure
- Treat
- Repair scars
- Permanent whitening
- Guaranteed results
- FDA

#### 8.3 Image Content Plan

Plan 6-8 images depending on product complexity:
1. Main product clarity image.
2. Product benefit / buyer use case image.
3. Ingredient or texture image.
4. OEM/ODM customization image.
5. Packaging customization image.
6. Factory / lab / QC trust image.
7. MOQ / sample / delivery process image.
8. Certificate / testing support image when useful.

Across the image set, include at least three factory or supplier attributes:
- Factory Strength.
- Professional Manufacturing.
- Cleanroom Production.
- R&D Support.
- QC Inspection.
- Raw Material Check.
- Filling & Packaging Control.
- Batch Production.
- Export Document Support.
- Private Label / OEM.
- Custom Formula.
- Custom Logo.
- Custom Packaging.
- Low MOQ.
- Fast Sample Support.

For each image, include:
- Image purpose.
- Recommended ratio.
- Core visual.
- Product constraints.
- Required text.
- B2B signal to emphasize.
- Elements to avoid.
- Copy-ready English prompt for ChatGPT.

For main images, also include:
- Suggested collage pattern: A, B, or C.
- Product hero position.
- Top strip text.
- Required side panels.
- Exact short English text to place in each panel.

### Step 9: Compliance Check

Check:
- B2B style, not retail-only style.
- Safe cosmetic language.
- No medical/therapeutic claims.
- No unsupported certifications.
- No fake capacity, ingredients, or lab results.
- OEM/ODM and procurement information are clear.
- To be confirmed fields are visible.

## Output Format

```markdown
# 阿里曝光&Accio推荐优化报告

## 1. 当前判断
- 产品识别清晰度：
- 买家场景清晰度：
- OEM/ODM 信号：
- 采购参数完整度：
- 工厂信任信号：
- 图片信息清晰度：
- Accio/AI 推荐友好度：__/100
- 主要问题：

## 2. 标题优化
- 推荐最终标题：
- 备选标题：
- 标题逻辑说明：

## 3. 关键词矩阵
- 核心产品词：
- OEM/ODM 词：
- 买家身份词：
- 功能/场景词：
- 采购决策词：

## 4. 属性与采购信息
- 建议属性：
- MOQ / Sample / Lead Time：
- 定制能力：
- To be confirmed：

## 5. 详情页结构优化
- 推荐结构：
- 首屏文案：
- Supplier Proof Section：
- FAQ：
- Inquiry CTA：

## 6. AI 可读供应商信号
- 工厂能力：
- 研发/配方：
- 包装定制：
- 品控：
- 证书/检测：
- 适合买家：

## 7. 完整图片优化建议
### 7.1 整体图片风格
### 7.2 图片文字规范
### 7.3 图片内容规划
### 7.4 每张图片的生成说明与英文提示词

## 8. 合规与风险提醒
- 禁用词：
- 不确定信息：
- 需要补充资料：
```

## Compliance Rules

Never use:
- FDA Approved.
- FDA Certified.
- Medical Grade.
- Cure.
- Treat.
- Therapeutic.
- Disease claims.
- Whitening.
- Bleaching.
- Permanent Lightening.
- Remove Melasma.
- Treat Infection.
- Guaranteed results.

Prefer:
- Brightening-looking.
- Even-looking skin tone.
- Daily care.
- Moisturizing.
- Hydrating.
- Refreshing.
- Glow care.
- Private Label.
- OEM.
- ODM.
- Custom Formula.
- Custom Packaging.
- Low MOQ.
- Factory Direct Supply.
- Testing Documents Available.

## Token Saving Rules

- Work on one product at a time.
- Read summary/reference files before full files.
- Do not load the full product library by default.
- Do not paste long HTML in final chat unless requested.
- If more than 6 product photos are provided, first classify photo usage instead of analyzing all images in detail.
- Keep final recommendations directly usable for manual Alibaba page editing and ChatGPT image generation.

## Final Delivery

Return:
- Accio/AI recommendation friendliness score.
- Final title.
- Keyword matrix.
- Attribute and procurement suggestions.
- Detail page structure and copy blocks.
- Complete image optimization plan.
- Copy-ready English image prompts.
- To be confirmed fields.
- Compliance risks.

## Continuation Prompt Rule

At the end of the output, add a short continuation prompt so the user can chain the next skill.

Use this format:

`输入 *** 继续下一步：可进入「阿里详情页HTML生成」，把已确认的详情页内容转成可复制到阿里编辑器的英文 HTML。`

If the user mainly needs compliance checking next, use:

`输入 *** 继续下一步：可进入「阿里详情页规则审计」，检查标题、图片文字和详情页文案是否有规则风险。`
