---
name: alibaba-product-listing-builder
description: Generate complete Alibaba.com B2B cosmetic product listings for private label, OEM/ODM, low MOQ, FDA/GMPC/MSDS-backed skincare and beauty products. Use when creating or improving Alibaba product titles, attributes, selling points, product descriptions, packaging/MOQ copy, FAQ, detail-page text, or listing-ready fields for cosmetics such as turmeric, kojic acid, vitamin C, body butter, cleansing pads, soaps, serums, creams, and black skin care products.
---

# Alibaba Product Listing Builder

## Workflow

Use this skill to turn a cosmetic product idea, formula, or SKU sheet into a listing-ready Alibaba product package.

1. Collect the listing inputs:
   - Product type, hero ingredients, function claims, target market, buyer type, MOQ, packaging, certificates, capacity, lead time, and customization options.
   - If missing, infer conservative defaults and mark assumptions.
2. Choose the buyer angle:
   - Private label brand owner: emphasize OEM/ODM, packaging, low MOQ, samples, certificate support.
   - Distributor/wholesaler: emphasize bulk supply, stable factory capacity, carton packing, repeat orders.
   - Amazon/TikTok/e-commerce seller: emphasize trendy claims, bundle potential, label-ready packaging.
   - African market buyer: emphasize melanin-friendly positioning, dark spot/uneven tone language, value packs, WhatsApp-ready follow-up.
   - US/EU buyer: emphasize INCI, MSDS, GMP/GMPC, FDA registration support when available, compliant wording.
3. Produce a structured output in this order:
   - Alibaba title, 3 title variations, recommended category, core attributes, search keywords, long-tail keywords, 5 selling points, short description, long description, OEM/ODM section, MOQ/package section, certification section, FAQ, and buyer follow-up message.
4. Keep claims compliant:
   - Prefer cosmetic wording: "helps improve the appearance of", "brightening look", "uneven skin tone", "dark spot appearance".
   - Avoid drug/medical promises: cure, treat disease, permanent whitening, guaranteed results, FDA approved product unless user has explicit proof.
5. Make the output practical for Alibaba publishing:
   - Titles should be keyword-rich but readable.
   - Use concise bullets for form fields.
   - Include copy that can be pasted into product descriptions or detail pages.

## Output Format

Use this template unless the user requests another format:

```text
Product Summary
- Product:
- Target market:
- Buyer type:
- Positioning:
- Key assumptions:

Alibaba Title

Title Variations
1.
2.
3.

Recommended Category

Core Attributes
- Product name:
- Form:
- Skin type:
- Function:
- Ingredient highlights:
- OEM/ODM:
- MOQ:
- Packaging:
- Certificates:
- Lead time:

Search Keywords

Long-tail Keywords

5 Selling Points

Short Description

Long Description

OEM/ODM Customization Copy

MOQ and Packaging Copy

Certification and Factory Strength Copy

FAQ

WhatsApp/Wangwang Follow-up
```

## References

Read `references/cosmetic-listing-patterns.md` when the product category, target market, or compliance wording needs more specific guidance.
