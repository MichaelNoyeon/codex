---
name: packaging-dieline-prepress
description: >-
  This skill is now a lightweight compatibility entry for cosmetic carton
  dieline and packaging pre-press tasks. Use when the user asks for 包装刀模印前设计,
  packaging dieline, carton expansion layout, cut/fold line layout, cosmetic box
  artwork, or 2D flat packaging board design. For the actual product box dieline
  workflow, use product-box-dieline-design.
---
# 已合并-包装刀模入口

## Status

This skill has been merged into:

`$product-box-dieline-design`

## Why

`packaging-dieline-prepress` and `product-box-dieline-design` both handled:
- Cosmetic carton box dieline artwork.
- 2D unfolded packaging layouts.
- Cut lines, fold lines, glue flaps, bleed, and safe zones.
- Panel assignment for front, back, sides, top, bottom, barcode, batch, and expiry areas.
- Print-ready flat artwork specifications.

To reduce duplicate behavior, keep the full workflow in `product-box-dieline-design`.

## Routing Rule

When this skill is triggered, route to `product-box-dieline-design`.

Do not run a separate packaging workflow here.

## Continuation Prompt Rule

At the end of any compatibility response, add:

`输入 *** 继续下一步：进入「产品纸盒设计」，按 Logo、标签图、刀模尺寸和包装文案生成 2D 平面纸盒刀模方案。`
