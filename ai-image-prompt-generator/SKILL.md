---
name: ai-image-prompt-generator
description: Generate B2B cosmetic product image and video prompts for Alibaba International Station, Accio, Canva, Sora, Midjourney, Flux, and product photography workflows. Use when creating OEM/ODM skincare visuals, private label packaging mockups, Alibaba main images and detail-page banners, factory/lab/quality-control scenes, black skin care advertising visuals, clean premium product shots, or prompts that must preserve an existing logo, label, bottle, jar, tube, or packaging design.
---

# AI Image Prompt Generator

## Core Goal

Convert product information, reference photos, or page goals into practical image/video prompts for B2B cosmetic sales. Prioritize inquiry conversion, product trust, factory capability, customization value, and professional buyer confidence over retail-style lifestyle fantasy.

## Required Reasoning

Before writing prompts, identify:

1. Asset purpose:
   - Alibaba main image, detail-page banner, ingredient scene, texture macro, model-use scene, factory/OEM scene, lab/QC scene, certification/trust scene, packaging customization mockup, social ad, or short video.
2. Buyer context:
   - Brand owner, importer, distributor, wholesaler, spa/salon buyer, Amazon/ecommerce seller, or private label startup.
3. Product identity:
   - Product type, packaging format, logo, label text, colors, cap/pump/dropper style, container material, size impression, and any existing brand elements.
4. Market direction:
   - US/EU clean skincare, African beauty market, Middle East beauty market, natural/ingredient-led skincare, clinical dermatology-inspired, luxury spa, TikTok ecommerce, or Alibaba B2B factory direct.
5. Output platform:
   - Midjourney/Flux still image, Sora video, Canva design brief, product photography direction, or Alibaba detail-page shot list.

## Product Preservation Rules

When the user provides a product image or existing package design:

- Require the logo, label text, bottle/jar/tube shape, colors, cap/pump/dropper, material, and packaging proportions to remain unchanged.
- Do not invent new label claims, certification logos, award badges, barcodes, QR codes, FDA/CE/GMP/ISO marks, or regulated symbols.
- Do not change spelling on the package.
- Do not place readable marketing text into generated images unless the user provides exact copy and asks for it.
- Prefer prompts such as "keep all existing package artwork exactly unchanged" and "no new text, no altered logo, no invented certification marks."

## B2B Cosmetic Compliance

Avoid medical, therapeutic, and absolute claims. Do not write prompts that imply guaranteed treatment, curing disease, permanent whitening, instant scar removal, acne cure, eczema cure, or dramatic before/after transformation.

Use safer visual and text directions:

- Brightening appearance, even-looking skin tone, hydrated look, smoother-looking skin, radiant glow, nourishing texture.
- Suitable for private label skincare, cosmetic use, OEM/ODM presentation, factory direct supply.
- Lab testing, quality inspection, clean production, packaging customization, bulk order, formulation support.

For black skin care visuals, use respectful, premium, realistic representation. Avoid exaggerating skin tone contrast, poverty stereotypes, harsh before/after comparisons, or unrealistic "skin bleaching" imagery.

## Visual Style Defaults

Use these defaults unless the user asks otherwise:

- Premium commercial product photography.
- Clean composition with clear product visibility.
- Realistic lighting and materials.
- B2B trust cues: factory, lab, QC, bulk packaging, ingredients, formulation, private label display, carton/batch context.
- Minimal readable text inside generated images.
- No cluttered backgrounds, fake certificates, fake awards, distorted hands, warped labels, or over-retouched skin.

## Prompt Construction

Each image prompt should include:

- Subject and product placement.
- Exact preservation instruction when using a reference product.
- Background and environment.
- Lighting and camera angle.
- Material and texture details.
- Model details only when relevant.
- Composition and buyer-facing purpose.
- Text restrictions.
- Negative prompt.

For Alibaba main images:

- Use a clean white or light neutral background.
- Keep the product large, centered, sharp, and commercially clear.
- Avoid props that hide the product or make the image look like retail social media.

For detail-page banners:

- Include a clear story: ingredient, formula texture, factory strength, lab testing, customization, bulk production, or target market.
- Leave space for later layout text, but do not generate unreadable text in the image.

For factory/OEM visuals:

- Show realistic production lines, filling machines, lab technicians, QC inspection, packaging samples, cartons, and clean manufacturing environments.
- Avoid implying a certification unless the user has confirmed it.

## Output Format

Use this format by default:

```text
Creative Direction
- Goal:
- Buyer:
- Style:
- Target market:
- Product identity to preserve:
- Compliance notes:

Image Prompt 1: Alibaba Main Image
Prompt:
Negative prompt:

Image Prompt 2: Detail Page Banner
Prompt:
Negative prompt:

Image Prompt 3: Ingredient / Texture Scene
Prompt:
Negative prompt:

Image Prompt 4: Factory / OEM Trust Scene
Prompt:
Negative prompt:

Image Prompt 5: Model / Lifestyle Scene
Prompt:
Negative prompt:

Sora Video Prompt

Canva Design Brief
- Canvas/use case:
- Layout:
- Image direction:
- Text placeholders:
- Brand/package preservation:

Alibaba Detail Page Shot List
1.
2.
3.
4.
5.
```

If the user asks for a simpler result, provide only 3 prompts:

1. Main product image.
2. Detail-page banner.
3. Short video prompt.

## Platform Notes

For Midjourney:

- Write one polished paragraph per prompt.
- Add practical camera/style details.
- Keep negative prompt separate when useful.
- Avoid relying on parameters unless the user asks for them.

For Flux:

- Use direct, literal descriptions.
- Be explicit about product preservation and no text changes.
- Put constraints in plain language.

For Sora:

- Describe duration, camera movement, scene sequence, lighting, product handling, and ending frame.
- Keep motion realistic and product identity stable.
- Avoid asking for readable small text unless supplied by the user.

For Canva:

- Treat the output as a designer brief, not only an image prompt.
- Include layout, hierarchy, background direction, product placement, text placeholders, and export use.

## Useful English Claim Style

Prefer B2B-safe phrases:

- OEM/ODM private label skincare
- Custom formula and packaging available
- Factory direct supply
- Low MOQ for trial orders
- Bulk order support
- Quality inspection and lab testing
- Suitable for brand owners, distributors, and wholesalers
- Helps skin look hydrated, smooth, radiant, and even-toned

Avoid:

- Cure, heal, treat, guaranteed, permanent, medical grade unless verified, FDA approved unless verified, removes all scars, whitens permanently, before and after miracle results.
