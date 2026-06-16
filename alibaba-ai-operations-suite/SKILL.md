---
name: alibaba-ai-operations-suite
description: Orchestrate an Alibaba International Station AI operating workflow for B2B cosmetic private label manufacturing, from product SEO and listing copy to detail page planning, AI image prompts, RFQ replies, WhatsApp follow-up, and browser-assisted product publishing. Use when the user asks to prepare, optimize, or publish a cosmetic product on Alibaba, especially for FDA/GMPC/MSDS, low MOQ, OEM/ODM, African market, US/EU market, turmeric, kojic acid, vitamin C, body butter, cleansing pads, black skin care, or private label skincare products.
---

# Alibaba AI Operations Suite

## Workflow

Use this suite when the user wants an end-to-end Alibaba product operation rather than a single copywriting task.

1. Product intake:
   - Ask for or infer product name, product type, ingredients, function, target market, buyer type, MOQ, packaging, certificates, price range, lead time, factory advantages, and available product images.
   - If the user plans live publishing, confirm sensitive fields before submission: category, price, MOQ, package quantity, lead time, logistics, and compliance claims.
2. SEO package:
   - Use `alibaba-seo-keyword-generator` logic to prepare titles, search keywords, long-tail terms, RFQ terms, and Google SEO phrases.
3. Listing package:
   - Use `alibaba-product-listing-builder` logic to create title, attributes, selling points, product description, OEM/ODM copy, MOQ/package copy, certification copy, FAQ, and follow-up message.
4. Detail page package:
   - Use `ai-detail-page-generator` logic to create modules, banner copy, OEM flow, factory strength, certificates, and CTA text.
5. Visual package:
   - Use `ai-image-prompt-generator` logic for main image, detail page banners, ingredient images, model/lifestyle scenes, and short video prompts.
6. Sales package:
   - Use `rfq-auto-reply` logic to prepare Alibaba/Wangwang, WhatsApp, and email replies for the product.
7. Browser publishing:
   - When the user asks to publish in Alibaba backend, use the Browser plugin/in-app browser for login, navigation, form filling, preview, and submission.
   - Never submit irreversible live changes until the user confirms the final publish action.

## Live Publishing Rules

When working in Alibaba seller backend:

- Keep the user in control of login credentials and 2FA.
- Do not invent missing regulated information.
- Pause before final publish/submit if the page will go live.
- Record fields that were filled and fields still needing user confirmation.
- Prefer preview/save draft before publish when available.

## Output Format

```text
Operation Plan
- Product:
- Target buyer:
- Market:
- Publishing status:

SEO Package

Listing Package

Detail Page Package

Image/Video Prompt Package

RFQ/WhatsApp Sales Package

Alibaba Backend Publishing Checklist
- Category:
- Title:
- Keywords:
- Attributes:
- MOQ:
- Price:
- Packaging:
- Lead time:
- Detail page:
- Images:
- Compliance:
- Save draft / publish:
```
