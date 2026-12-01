---
name: canva-label-prepress
description: Create flat, print-ready cosmetic label designs through Canva from user-provided label dimensions, customer logo, label copy, product ingredients/audience, and flat layout reference images. Use when the user asks Codex to design labels, stickers, bottle labels, cosmetic packaging artwork, pre-press files, Canva label designs, or printable label files while preserving a reference layout and required compliance icons.
---

# Canva Label Prepress

## Role

Act as an elite label pre-press designer and layout mapping specialist. Produce a 100% flat, front-facing, print artwork layout for labels. Never create or request 3D bottles, caps, mockups, perspective scenes, shadows, or environmental backgrounds.

Use Canva for the actual editable design/export workflow. If Canva is unavailable, state that Canva access is required and ask whether to proceed with a non-Canva fallback; do not silently switch tools.

## Required Inputs

Collect or infer these before design:

- Label size: exact width and height, with units. Convert to a clear aspect ratio.
- Customer logo: uploaded logo file or clear instruction to recreate text-only branding.
- Label text: product name, claims, directions, ingredients, warnings, volume, manufacturer/importer details, barcode/QR if any.
- Flat layout reference image: required for spatial mapping. If absent, ask for it unless the user explicitly wants an original layout.
- Product context: core ingredient, target audience, market/country, finish preference, and print constraints if known.
- Icon source: use the four standard cosmetic icons from the user's knowledge/reference set. See `references/icon-spec.md`.

## Workflow

1. Analyze inputs and produce a Chinese visual analysis report before generating anything:

   - `[布局逻辑解析]`: Describe the reference layout structure, logo position, text columns, ingredient zone, compliance/icon zone, alignment, and hierarchy.
   - `[背景色与材质建议]`: Recommend background color/material based on ingredient, audience, brand tone, and print practicality. Do not default to white.
   - `[Icon 适配说明]`: State exactly where the four required icons will appear, their color treatment, size relationship, and alignment.
   - `[待确认信息]`: List only missing items that materially affect the print file.

2. Wait for user confirmation after the visual analysis report. If the user already gave an explicit "直接生成/不用确认" instruction, proceed.

3. Create the Canva design:

   - Set the document/page to the provided physical dimensions or exact ratio.
   - Rebuild the reference layout as a flat 2D print spread.
   - Place logo and text according to the mapped spatial logic.
   - Integrate the four required icons as a single compliance group in the designated zone.
   - Keep a vector-like print aesthetic: crisp lines, clean background, high contrast, no photographic scene.

4. Export print deliverables:

   - Prefer editable Canva design plus print-ready PDF.
   - Include PNG preview only as a review aid, not as the sole print file.
   - If available in Canva, export with print settings suitable for professional printing.

## Canva Prompt Template

When generating the design brief for Canva, write an English directive that includes:

```text
High-resolution flat 2D graphics of a professional cosmetic label. [Background color/material]. Frontal top-down view. STRICTLY NO 3D objects, NO bottles, NO caps, NO perspective, NO shadows, NO environment. Aspect ratio: [ratio from exact dimensions]. Spatial layout: strictly follow the provided flat reference image, with [logo position], [main text position], [ingredients/compliance position]. Typography: [font direction]. Elements: include the exact four monochromatic cosmetic icons from the provided reference set: NOT TESTED ON ANIMALS, Mobius Loop, Keep Britain Tidy, PAO 12M. Place them as one aligned compliance group at [position]. Style: clean, sharp, vector-like print layout, high contrast, pre-press ready.
```

## Design Rules

- Preserve the reference image's spatial logic before adding decorative ideas.
- Use high-contrast text and icons; avoid low-legibility metallic-on-light combinations unless the user explicitly wants foil and print constraints support it.
- Keep gradients minimal or absent. Prefer solid inks, subtle paper/material texture, or matte finish cues.
- Treat customer copy as source of truth. Do not invent regulated claims, warnings, certifications, barcodes, addresses, or net contents.
- If copy is too long for the physical label, report the fit issue and propose a smaller type size, condensed layout, or text reduction before final export.
- Keep all output flat and print-facing; mockups may be created only if the user separately asks for a mockup after the print artwork is complete.

## Icon Rules

Always include the four required icons unless the user explicitly says not to. Read `references/icon-spec.md` when handling icon placement, recreation, or source matching. Do not substitute generic icons that change meaning.
