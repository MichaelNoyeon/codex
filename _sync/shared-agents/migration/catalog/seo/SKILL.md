---
name: seo
description: Lightweight compatibility router for SEO-related tasks. Use this when the user says SEO generally, but route specific work to the narrower installed skills: seo-audit for SEO audits and ranking diagnostics, copywriting for page copy, cro for conversion optimization, competitor-profiling for competitor research, and analytics for tracking/measurement. Do not run a separate broad SEO workflow here.
metadata:
  version: 1.0.4
---

# 已合并-SEO入口

## Status

This skill is now a lightweight routing entry to reduce overlap with more specific SEO and marketing skills.

## Routing

Use:
- `seo-audit` for SEO audit, technical SEO, indexing, Core Web Vitals, traffic drops, ranking loss, or "why am I not ranking".
- `copywriting` for landing page, homepage, product page, or SEO content copy.
- `cro` for conversion rate optimization and page/form conversion problems.
- `competitor-profiling` for competitor SEO or competitor positioning research.
- `analytics` for GA4, GTM, tracking, attribution, or measurement setup.

## Rule

Do not run a separate broad SEO workflow from this skill. Pick the narrower matching skill and continue there.

## Continuation Prompt Rule

At the end of any compatibility response, add:

`输入 *** 继续下一步：进入更具体的 SEO/营销 skill，例如「SEO审计」「营销文案」或「转化率优化」。`
