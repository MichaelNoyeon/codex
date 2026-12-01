---
name: international-cosmetic-compliance-docs
description: >-
  This skill is now a lightweight compatibility entry for international cosmetic
  compliance document drafting. Use when the user asks for EU/UK/ASEAN cosmetic
  compliance documents, MSDS/SDS, INCI list, microbiological report, heavy metal
  report, stability report, COA, FSC, CPSR-related support documents, or
  regulatory document templates. For the actual document package workflow, use
  cosmetics-cpsr-compliance.
---
# 已合并-国际合规文档入口

## Status

This skill has been merged into:

`$cosmetics-cpsr-compliance`

## Why

`international-cosmetic-compliance-docs` and `cosmetics-cpsr-compliance` both handled:
- MSDS/SDS 16-section drafts.
- Full INCI lists.
- Microbiological report templates.
- Heavy metals report templates.
- Stability test templates.
- COA templates.
- FSC application drafts.
- EU/UK/ASEAN cosmetic compliance preparation.

To reduce duplicated behavior and avoid conflicting document rules, keep the full workflow in `cosmetics-cpsr-compliance`.

## Routing Rule

When this skill is triggered, route to `cosmetics-cpsr-compliance`.

Do not generate separate compliance documents from this skill.

## Safety Rule

All compliance documents are draft templates only. Do not present drafts as final government certificates, accredited lab reports, legal approvals, or verified test results unless the user provides issued proof.

## Continuation Prompt Rule

At the end of any compatibility response, add:

`输入 *** 继续下一步：进入「化妆品合规文档包」，按产品配方和资料逐份生成 MSDS、INCI、检测模板、COA 和 FSC 草案。`
