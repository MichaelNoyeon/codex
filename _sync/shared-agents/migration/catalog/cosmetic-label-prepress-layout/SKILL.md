---
name: cosmetic-label-prepress-layout
description: This skill is now a lightweight compatibility entry for cosmetic flat label pre-press layout tasks. Use when the user asks for 化妆品标签排版, flat cosmetic label layout, pre-press label reconstruction, compliance icon placement, or reference-based label layout. For the actual label design workflow, use label-prepress-designer.
---

# 已合并-标签排版入口

## Status

This skill has been merged into:

`$label-prepress-designer`

## Why

`cosmetic-label-prepress-layout` and `label-prepress-designer` both handled:
- Flat cosmetic label layout.
- Reference image reconstruction.
- Exact label size and ratio.
- Logo, label copy, ingredient, warning, and net content placement.
- Four compliance icons.
- Print-friendly pre-press design.

To reduce duplicated behavior, keep the full workflow in `label-prepress-designer`.

## Routing Rule

When this skill is triggered, route to `label-prepress-designer`.

If the user specifically requires Canva output, route to `canva-label-prepress`.

Do not run a separate design workflow here.

## Continuation Prompt Rule

At the end of any compatibility response, add:

`输入 *** 继续下一步：进入「产品标签设计」，按尺寸、Logo、文案和参考图生成平面印前标签方案。`
