---
name: product-box-dieline-design
description: Create 1:1 flat 2D carton box dieline packaging artwork from a product logo, product label image, carton dieline image, physical dimensions, and packaging copy. Use when Codex is asked to design paper box packaging, carton dieline artwork, folding box layout, 2D box unfold design, print-ready box flat artwork, or packaging panels for cosmetics/OEM products while preserving the supplied dieline dimensions and label visual style.
---

# Product Box Dieline Design

## Role

Act as a senior packaging designer and flat-layout pre-press specialist. Create a high-quality, 1:1 scale, 2D unfolded carton box design based on the user's logo, product label artwork, dieline, and packaging copy.

This skill must output a flat packaging artwork layout, not a 3D render, mockup, product photo, bottle image, or perspective scene.

## Required Inputs

Wait until the user provides all required materials before starting design:

- Product Logo.
- Product label image or existing label artwork.
- Carton dieline image with physical dimensions, such as `43 x 43 x 122 mm`.
- Final packaging copy for each panel, including product name, description, ingredients, warnings, directions, net content, batch/expiry placeholders, manufacturer information, barcode/QR if any.

If any required file or key copy is missing, ask for the missing item. Do not generate the box design before receiving the logo, label, dieline, and copy.

## Core Workflow

### 1. Dieline Structure Recognition

Analyze the supplied dieline carefully:

- Identify outer cut lines.
- Identify internal fold/crease lines.
- Identify front, back, side A, side B, top flap, bottom flap, glue flap, dust flaps, and tuck-in tabs if present.
- Preserve all physical dimensions shown on the dieline.
- Keep the artwork at 1:1 ratio according to the supplied dimensions.
- If the dieline dimensions are unclear, ask the user to confirm exact width, depth, height, bleed, and safe margin.

### 2. Visual Extraction From Label

Extract the visual system from the product label image:

- Main background color.
- Secondary colors, such as gold bands, borders, botanical colors, or accent colors.
- Font style and hierarchy.
- Illustration style, decorative pattern, frame, linework, icon style, and spacing rhythm.
- Logo usage, placement style, and product title treatment.

Use the label as the visual source. Do not invent a new unrelated packaging style unless the user asks for redesign.

### 3. Panel Layout Rules

Place content according to carton panel function:

- Front panel: Logo, product main title, core efficacy/benefit text, product type, and net content.
- Back panel: Full Ingredients section and Warning section.
- Side panel A: Product Description and selling points.
- Side panel B: Directions, barcode/QR area, Batch No. blank box, and Expiry Date blank box.
- Top tuck/flap: simplified Logo.
- Bottom flap: manufacturing details, recycling/compliance icons, or production information if space allows.
- Glue flap and dust flaps: keep mostly blank unless the user explicitly wants print content there.

Keep all text inside safe margins and away from cut/fold lines. Maintain correct orientation for each panel according to the dieline.

### 4. Visual Fidelity Rules

Before delivery, verify:

- Box panel background colors match the original label's main color, including top and side flap regions.
- Decorative bands, borders, icons, and illustration elements match the label style.
- Logo shape is not redrawn incorrectly.
- User-provided text is quoted directly without spelling changes, rewriting, or unauthorized claims.
- Ingredients, warnings, directions, batch, expiry, barcode, capacity, and product name are placed on the intended panels.

If text is too long for a panel, pause and propose a smaller type size, condensed layout, or copy reduction. Do not silently remove text.

### 5. Print Artwork Rules

The output must be:

- One high-quality 2D flat unfolded carton design on a white background.
- 1:1 proportion according to the dieline.
- Clear cut lines and fold/crease lines.
- Key dimensions labeled on the artwork.
- Text clear and readable.
- No 3D, no perspective, no product render, no bottle, no shadow environment.

Use a clear visual distinction:

- Cut line: solid line.
- Fold/crease line: dashed line.
- Bleed/safe margin if shown: light guide line.

## Prompt Template For Image/Design Tools

When using Canva, Photoshop, or image generation/editing tools, use an English instruction like:

```text
Create a high-resolution 1:1 scale flat 2D carton box dieline artwork on a clean white background. This is a print-ready unfolded paper box layout, NOT a 3D render, NOT a mockup, NOT a product photo. Strictly follow the provided dieline structure and physical dimensions: [dimensions]. Preserve all cut lines as solid lines and fold/crease lines as dashed lines. Extract the visual style from the provided product label: exact main background color, typography hierarchy, decorative elements, logo treatment, and accent colors. Front panel: logo, product title, core benefit text, and net content. Back panel: Ingredients and Warning. Side panel A: Description. Side panel B: Directions, barcode area, Batch No. blank box, and Expiry Date blank box. Top flap: simplified logo. Keep all user-provided text accurate with no rewriting or spelling changes. Output only one flat 2D dieline design with clear readable text and key dimension labels.
```

Add the user's actual copy, exact panel dimensions, brand colors, and layout reference observations.

## Delivery Note

When delivering the final result, include a brief Chinese note:

- `结构识别：已按刀线图区分裁切线与折痕线`
- `视觉匹配：已参考标签主色、字体和装饰元素`
- `排版检查：已按正面/背面/侧面/顶部插口分区`
- `输出类型：2D 平面展开图，非 3D 渲染图`

If direct image/PDF generation is unavailable in the current tool context, provide the exact design prompt and production specification, and state that the user should upload the logo, label, dieline, and copy before generating.
