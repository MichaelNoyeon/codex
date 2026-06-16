# Alibaba.com International Station Detail Page Rules Baseline

Last local update: 2026-05-27.
Primary seller context: Noyeon Cosmetic, a B2B cosmetics factory helping buyers customize private-label/OEM/ODM cosmetic products.

## Source URLs To Re-Check

- Yuque: AI+结构化商详介绍及使用教程
  `https://www.yuque.com/liangdan-5gae1/kenyau/ikv2cgbdpom80lgt?singleDoc`
- Alibaba.com Rule Center home
  `https://rulechannel.alibaba.com/icbu#/`
- Alibaba training portal
  `https://peixun.alibaba.com/`
- Alibaba Rule Center Product Listing Policy
  `https://rulechannel.alibaba.com/icbu?type=detail&ruleId=2047&cId=1308#/rule/detail?ruleId=2047&cId=1308`
- Alibaba Rule Center category qualification access rules for mainland China suppliers
  `https://rulechannel.alibaba.com/icbu?type=detail&ruleId=11004008&cId=1275#/rule/detail?ruleId=11004008&cId=1275`
- Noyeon Cosmetic store
  `https://noyeoncosmetic.en.alibaba.com`

## Structured Product Detail Rules

Source checked: Yuque structured-detail guide, visible page dated 2026-04-20.

- Alibaba launched structured product details to standardize detail-page expression, improve decoration efficiency, and improve buyer browsing experience.
- Structured-detail content is included in search indexing and can be surfaced in AI Search product-details sections.
- If all structured-detail modules are completed and the product has no severe quality issue, product quality score may receive `+0.1`.
- Product images are required. Other modules are optional in the form, but should be completed as much as possible for a stronger detail page.
- Existing products can use AI one-click backfill from old descriptions. The seller must manually inspect generated content before publishing because AI is not guaranteed to be fully accurate.
- Before saving/publishing, sellers can return to old detail mode. After saving/publishing in the new structured format, old detail content is not retained.
- Company introduction, company images, and FAQ can be saved as a company-level template and reused across categories.
- Some image galleries support text descriptions; whether this is available depends on the actual publishing page.
- New products created through category-based posting can use structured details. Other posting modes may be supported according to platform rollout.

## Structured Detail Phase 2 And 3

- Phase 2 is `AI商详一键装修`: after completing the phase-1 structured form, the seller can choose a template and enter an editor to adjust fonts, module order, tables, and product marketing/product-guide modules.
- Phase 2 is not mandatory. Sellers with low styling needs can use phase 1 only.
- If the seller only needs tables or related-product marketing, choose `通用排版` rather than full AI industry layout.
- Phase 2 one-click AI decoration is not batch-supported in the checked guide; prioritize key SKUs first.
- Phase 3 is described as detail-page analysis plus one-click optimization: analyze the current detail page, generate multiple optimization plans, then let the seller choose and apply one.

## Front-End Display Order

From the Yuque guide:

- Mobile: product selling points appear before the product detail video; product images appear after the video; company description and company galleries follow; packaging and delivery gallery appears near the end; FAQ appears last.
- PC: product selling points appear first, before the video if present; product images appear after the video; company description and company images follow; company gallery names appear as subtitles; FAQ appears last.

## Product Listing Policy Baseline

Source checked: Alibaba Rule Center Product Listing Policy, version number visible as `20221104`.

- The seller is responsible for ensuring that listed products are not prohibited or restricted by laws in any relevant jurisdiction.
- Alibaba may prohibit or restrict products that are controversial even if not explicitly prohibited by law.
- Prohibited or high-risk examples include illegal-activity items, hateful/discriminatory items, chance-based promotions such as lotteries or raffles, securities/investment interests, obscene sexual materials, and non-physical digital-currency-like items.
- The policy includes extensive prohibited/restricted categories such as illicit drugs, drug precursors, drug paraphernalia, flammable/explosive/hazardous chemicals, regulated products, weapons, infringing goods, and other controlled goods.
- Alibaba may change product restrictions at its discretion. Always re-check Rule Center notices before advising a seller to list a sensitive product.

## Category Qualification Rules For Cosmetics

Source checked: `【限售规则】阿里巴巴国际站类目资质准入规则（中国大陆供应商版）`, visible date 2023-02-07.

For China mainland suppliers, required qualifications must be submitted before publishing in applicable categories through `My Alibaba - 认证中心 - 证书上传 - 行业资质准入`.

Cosmetics and beauty rows visible in the checked rule:

- `Beauty & Personal Care >> Skin Care`: production sellers provide `化妆品生产许可证`; trading sellers provide authorization/procurement agreement proof for cosmetics and upload the required self-declaration template if requested.
- `Beauty & Personal Care >> Makeup`: production sellers provide `化妆品生产许可证`; trading sellers provide authorization/procurement agreement proof.
- `Beauty & Personal Care >> Fragrance & Deodorant >> Perfume`: production sellers provide `化妆品生产许可证`; trading sellers provide authorization/procurement agreement proof.
- `Beauty >> Beauty Equipment`: self-declaration template may be required.
- `Beauty > Aesthetic Medicine`: treated similarly to medical-device access in the visible table. This is not ordinary cosmetics; review medical-device rules and licenses before publishing.
- `Beauty & Personal Care >> Breast Care`: self-declaration template may be required.
- `Health & Medical >> Health Care Products >> Healthcare Supplement`: has separate health food/supplement qualification and COA requirements. Do not treat supplements as cosmetics.

Practical impact for Noyeon Cosmetic: present the business as a cosmetics factory only for categories backed by valid manufacturing licenses and product documentation. For aesthetic medicine, medical devices, supplements, or therapeutic products, pause and verify category permissions first.

## Intellectual Property And Content Rights

Rule Center highlights IP interpretation content and a 2026-04-22 merchant interpretation page. Re-check current IP pages before final advice.

Working baseline:

- Do not use third-party trademarks, logos, packaging trade dress, copyrighted photos, celebrity likenesses, event names/logos, or buyer brand examples unless the seller has explicit permission.
- Avoid showing famous-brand inspired packaging, `same as [brand]`, `dupe`, `inspired by`, or comparison claims that rely on another brand's reputation.
- Do not display certification logos such as SGS, FDA, ISO, GMP, CE, organic, vegan, halal, cruelty-free, or dermatologist-tested marks unless scope and authorization are verified.
- For private-label examples, use anonymized mockups or owned sample designs. Make clear that custom logo/packaging is available rather than implying ownership of buyer brands.

## Cosmetics Claim Rules For Detail Copy

These are practical compliance rules derived from Alibaba listing policy, category qualification risk, and common cosmetics regulatory risk. Re-check country-specific laws when targeting the US, EU, UK, Canada, or other regulated markets.

Prefer:

- `helps moisturize`, `supports a smoother-looking appearance`, `designed for oily/dry/sensitive-looking skin`, `private label available`, `custom formula/color/fragrance/package`, `samples available`, `documents available on request`.

Avoid unless proven and legally reviewed:

- Disease or drug claims: acne cure, eczema treatment, psoriasis treatment, wound healing, anti-inflammatory treatment, skin whitening as a medical effect, hormone change, pain relief.
- Guaranteed or absolute claims: `100% safe`, `no side effects`, `permanent`, `instant cure`, `guaranteed results`, `best`, `No.1`, `medical grade` without basis.
- Approval overstatements: `FDA approved cosmetics`, `CE approved cream`, `GMP certified product` if only the factory or process has a certificate.
- Before/after images or test claims unless the study, model release, and local advertising law basis are available.

## Recommended Detail Page Structure For Cosmetics OEM/ODM

Use structured-detail modules and Alibaba-safe wording:

1. Product selling points: product type, texture, target user/skin feel, customization options, MOQ/sample availability, private-label workflow.
2. Product images: clear product, texture, packaging options, size/volume, swatches where relevant, neutral mockups for custom branding.
3. Video: factory, filling, packaging, QC, texture demonstration, or packaging demonstration.
4. Product details: ingredients highlights without medical claims, available specifications, use scenario, customization menu, lead time, packaging, shipping.
5. Factory/company: production lines, R&D/formulation team, QC checks, clean workshop, certificates available on request, export experience.
6. Packaging/delivery: carton details, label/box/bottle options, sample and bulk lead times, shipping choices.
7. FAQ: OEM/ODM process, sample policy, MOQ, logo/package customization, lead time, documents, payment/trade assurance.

## Update Log

- 2026-05-27: Created baseline from Yuque structured-detail guide, Alibaba Rule Center homepage, Product Listing Policy, category qualification rule, and Alibaba training portal homepage.
