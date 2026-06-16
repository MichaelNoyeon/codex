---
name: alibaba-detail-page-rules
description: Review, summarize, audit, and update Alibaba.com International Station product detail page publishing rules for B2B sellers, especially cosmetics, skincare, makeup, perfume, OEM/ODM/private-label factories, structured product details, listing compliance, category qualification, intellectual property, prohibited/restricted products, marketing claims, and current rule-source verification.
---

# Alibaba Detail Page Rules

## Core Workflow

Use this skill when asked to create, review, optimize, update, or summarize Alibaba.com International Station product detail pages or listing rules.

1. Verify freshness before giving strict compliance advice. Open the official source URLs in `references/rules-summary.md`, especially Alibaba Rule Center and the Yuque structured-detail guide. Treat the local reference as a working baseline, not as the final authority.
2. Read `references/rules-summary.md` for the current baseline rules, cosmetics-specific checks, and update procedure.
3. If reviewing a seller's product detail page, classify the product first: skincare, makeup, perfume/fragrance, beauty equipment, aesthetic medicine, supplement/health care, or another category. Apply the category qualification and claim-risk rules before copywriting.
4. For Noyeon Cosmetic or similar factories, assume a B2B OEM/ODM/private-label context: emphasize manufacturing capability, formulation/customization process, MOQ, packaging options, quality controls, documents available on request, and realistic buyer-facing proof.
5. Output in Chinese unless the user asks otherwise. When producing listing copy, write buyer-facing English copy but keep compliance notes in Chinese if the user is Chinese-speaking.

## Detail Page Audit Checklist

For every Alibaba.com product detail page, check:

- Structured-detail completeness: product images are present; product selling points, product video, company description, company images, packaging/delivery, and FAQ are filled where available.
- Accuracy: title, category, attributes, images, certifications, MOQ, lead time, packaging, ingredients, functions, and customization options match the actual product and factory capability.
- No misleading or unverifiable claims: avoid absolute, medical, drug, disease-treatment, guaranteed-result, fake certification, fake origin, fake brand authorization, or unsubstantiated performance claims.
- Cosmetics compliance: skincare/makeup/perfume categories may require cosmetics production license for manufacturers; traders may need authorization/procurement proof and self-declaration depending on category.
- Prohibited/restricted products: do not list banned, controlled, hazardous, illegal, obscene, discriminatory, chance-based, securities, or non-physical digital-currency-like products.
- Intellectual property: do not use third-party trademarks, logos, celebrity images, sports event marks, copyrighted photos, brand packaging lookalikes, or certification marks unless authorization/evidence exists.
- Evidence: only mention FDA, GMP, ISO, MSDS/SDS, COA, CPSR, CPNP, CE, organic, cruelty-free, vegan, halal, or other certificates when the seller can provide valid proof and the wording does not imply approval beyond the certificate scope.
- Buyer trust: include factory photos, production process, QC steps, sample process, packaging options, shipping methods, private-label workflow, and after-sales support without overpromising.

## Update Procedure

When the user asks to update this skill:

1. Re-open the source URLs listed in `references/rules-summary.md`.
2. Search Alibaba Rule Center for these terms: `结构化商详`, `商品发布`, `Product Listing Policy`, `知识产权`, `类目资质准入`, `化妆品`, `护肤`, `彩妆`, `香水`, `禁限售`, `滥发信息`, `合规`.
3. Compare new dates, version numbers, rule IDs, and category tables against the local reference.
4. Update `references/rules-summary.md` with the exact source URL, date checked, rule title, practical impact, and any open uncertainties.
5. Keep SKILL.md concise. Put detailed rule text and examples in the reference file.
