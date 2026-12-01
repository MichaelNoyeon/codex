---
name: alibaba-beauty-b2b-hero-image
description: This skill is now a lightweight entry point for Alibaba beauty B2B main image and detail image prompt optimization. Use when the user asks for Alibaba cosmetic product main image prompts, detail image planning, OEM/ODM hero image prompt, B2B collage image structure, factory trust image modules, certificate strip wording, MOQ/OEM image panels, or image text rules. For full product exposure, title, keyword, detail page, and Accio/AI sourcing optimization, use noyeon-accio-product-publishing.
---

# 详情主图优化Promt

## Official Rule Baseline

执行任何国际站商品图片任务前，先读取 `D:\CODEX\knowledge\alibaba-official-rules-2026\official-rules.md`。首图尺寸、主体、文字、Logo、认证标识和违规元素要求以该文件及当前后台规则为准；如与本 Skill 冲突，以官方规则为准。

## Status

This skill has been merged into `noyeon-accio-product-publishing`.

Use this lightweight entry when the user focuses only on Alibaba cosmetic main image, detail image, or image prompt optimization.

For a complete product-link optimization package, use:

`$noyeon-accio-product-publishing`

## What This Skill Should Do

Produce image optimization advice only. Do not generate, upload, publish, save, or edit backend content.

The output should help the user send product photos plus a complete prompt package to ChatGPT for separate image generation.

## Image Prompt Scope

When this skill is triggered, create a concise image prompt plan covering:
- Alibaba 1:1 main image prompt.
- B2B collage layout.
- Product hero placement.
- Top certificate/document support strip.
- Ingredient or texture panel.
- OEM/ODM / Private Label panel.
- Factory / lab / QC trust panel.
- MOQ / sample / custom packaging panel.
- Safe English image text.
- Elements to avoid.

## Main Image Rules

Default ratio: `1:1`.

The product should be the visual hero and occupy about 45%-60% of the canvas.

Recommended panel text:
- Private Label / OEM Available.
- Custom Formula & Packaging.
- Factory Direct Supply.
- Low MOQ Support.
- Fast Sample Support.
- Strict Quality Control.
- Testing Documents Available.

Certificate/document wording must be support-safe unless proof is confirmed:
- GMPC Support.
- ISO 22716 Support.
- MSDS Support.
- COA Support.
- QC Inspection.

Never use FDA.

## Output Format

```markdown
# 详情主图优化Promt

## 1. 图片整体方向
- 风格：
- 色彩：
- 构图：
- B2B 信任信号：

## 2. 主图 Prompt
- 推荐比例：
- 核心画面：
- 需要出现的文字：
- 禁止出现：
- 英文 Prompt：

## 3. 详情图 Prompt 组
1. 产品清晰图：
2. 成分/质地图：
3. OEM/ODM 定制图：
4. 包装定制图：
5. 工厂/实验室/品控图：
6. MOQ / Sample / Delivery 流程图：

## 4. 合规提醒
- 禁用词：
- 需要确认的信息：
```

## Redirect Rule

If the task also includes Alibaba title, keyword, attributes, detail page, Accio exposure, or AI sourcing recommendation optimization, switch to `noyeon-accio-product-publishing`.

## Continuation Prompt Rule

At the end of the output, add:

`输入 *** 继续下一步：可进入「阿里曝光&Accio推荐优化」，把图片方案和标题、关键词、详情页结构一起做成完整优化包。`
