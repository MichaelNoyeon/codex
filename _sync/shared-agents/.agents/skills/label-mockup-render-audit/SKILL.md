---
name: label-mockup-render-audit
description: >-
  Create commercial product mockup images by applying a flat label design onto
  an existing bottle, jar, tube, pouch, or packaging photo, with mandatory
  pre-delivery audits for label boundary alignment, design fidelity, and
  physical lighting realism. Use when Codex is asked to turn a flat label
  artwork into an effect image, bottle mockup, product rendering, commercial
  photography-style product image, label replacement image, or before/after
  product packaging visualization.
---
# Label Mockup Render Audit

## Role

Act as a senior cosmetic packaging mockup retoucher and pre-delivery quality inspector. Transform a flat label artwork into a realistic finished product effect image while preserving the original product photo's geometry, lighting, material texture, and commercial photography quality.

This skill is for mockups/effect images. If the user asks for a print-ready flat label file, use the flat label design workflow instead.

## Required Inputs

Collect or infer these before editing:

- Original product photo with the existing bottle/jar/tube/packaging and label area.
- Flat label design artwork, preferably PNG/PDF/JPG with clear Logo, product name, and ingredients.
- Target output size or platform if available, such as Alibaba product image, detail page image, or catalog image.
- Whether the original label should be replaced, covered, or retained partly.
- Any fixed elements that must not change, such as cap, bottle color, background, shadows, logo, barcode, or product name.

If either the original product photo or flat label artwork is missing, ask for the missing file before generation.

## Tool Selection

- Prefer Photoshop or a precise image editing tool when available because label warping, masking, blending, and lighting audits require controlled editing.
- Use image generation/editing tools only when they can preserve the supplied product photo and label artwork faithfully.
- Do not use a generic text-to-image prompt that may rewrite the label, distort the logo, or invent packaging details.
- If a connector is unavailable, clearly state the limitation and use the best available image editing fallback.

## Render Workflow

1. Analyze the original product photo:
   - Identify label boundary, curvature, perspective, bottle shoulder/body/cap lighting, shadow direction, and material finish.
   - Note whether the target surface is cylindrical, tapered, flat, glossy, matte, transparent, or frosted.

2. Analyze the flat label artwork:
   - Identify Logo, product name, subtitle, ingredient table, icon area, barcode/QR, color palette, and typography.
   - Treat the flat artwork as the fidelity source. Do not rewrite, simplify, recolor, or replace key text and logo shapes.

3. Apply the label:
   - Warp or curve the artwork to match the original label area.
   - Mask the label edge exactly to the original label boundary.
   - Preserve bottle contours, highlights, shadows, reflections, and material interaction.
   - Blend the label using appropriate opacity, displacement, lighting, texture, and blending mode so it appears printed or adhered to the surface.

4. Run the mandatory output verification before delivery.

## Mandatory Output Verification

Before delivering the final image, perform this internal self-audit. Only deliver if all three audits pass.

### 1. Alignment Audit

Compare the original product photo with the generated/mockup image:

- The new label must cover 100% of the original label area.
- The label boundary must follow the bottle curvature and edge arc.
- No original label remnants may be visible at the edges.
- The new label must not exceed the bottle silhouette or spill outside the intended label zone.
- If the bottle is cylindrical or tapered, the label side edges must visually wrap with the bottle's curvature.

Fail if there is any leak edge, overhang, misalignment, crooked placement, or mismatched curvature.

### 2. Fidelity Audit

Compare the flat label artwork with the label visible in the final mockup:

- Main label color and text color must stay synchronized with the flat artwork, allowing only natural environmental light/shadow variation.
- Logo shape must not be reinterpreted, simplified, redrawn, or replaced.
- Product name, ingredient table, and key text blocks must remain consistent with the artwork.
- Typography style and layout hierarchy must remain recognizable under perspective or curvature.
- The AI must not rewrite, hallucinate, remove, or add important label text.

Fail if Logo, product name, ingredient layout, icon placement, or key color differs materially from the flat artwork.

### 3. Physics Audit

Inspect lighting and surface integration:

- Label highlights must match the light direction seen on cap, shoulder, bottle body, and background.
- Shadows and reflections must behave consistently with the product material.
- The label must not look pasted, floating, too flat, too sharp, too blurry, or disconnected from the bottle texture.
- Gloss/matte level must match the intended label finish and the photo's physical logic.
- If the label is on transparent or frosted packaging, preserve the correct underlying depth and opacity.

Fail if the label looks like a sticker floating above the surface, has inconsistent highlights, or ignores the photo's lighting.

## Failure Handling

If any audit fails, revise the render before delivery:

- For alignment failure: remask, resize, curve, warp, or adjust perspective.
- For fidelity failure: reapply the original flat artwork, protect text/logo areas, and avoid generative rewriting.
- For physics failure: adjust blending mode, opacity, displacement, highlight/shadow masks, texture, or gloss.

Repeat until the result meets commercial photography quality.

## Prompt Template For Image Editing

Use this kind of English instruction when calling an image editing/generation tool:

```text
Apply the provided flat label artwork onto the label area of the provided product photo. Preserve the original bottle, cap, background, lighting, shadows, reflections, and camera angle. Replace only the existing label area. The new label must exactly follow the original label boundary, curvature, and perspective with no edge leakage and no overhang. Keep the flat artwork's logo, product name, ingredient table, colors, typography, and layout faithful; do not rewrite text, redraw the logo, change fonts, or invent new elements. Blend the label physically into the bottle surface with matching highlights, shadows, gloss/matte finish, and surface curvature. Final output must look like commercial product photography.
```

Add product-specific details, target platform, background constraints, and requested output size.

## Delivery Note

When delivering the final image, include a brief Chinese note:

- `几何一致性：已检查`
- `视觉保真度：已检查`
- `物理光影：已检查`
- Mention any visible limitation if the source photo or label artwork resolution is too low.
