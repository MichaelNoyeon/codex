---
name: noyeon-shortcut-phrase-production
description: >-
  Create Alibaba International Station quick reply libraries for Noyeon B2B
  cosmetics OEM/ODM products, then format them into system-compatible XML or
  CSV. Use when the user wants buyer-facing English shortcut phrases, batch
  phrase libraries, XML import files, CSV import files, or troubleshooting for
  shortcut import compatibility.
---
# Noyeon Shortcut Phrase Production

## Purpose

Turn product information into reusable Alibaba buyer chat phrases and export them in a format that can be imported into shortcut systems.

Default deliverables:

1. Buyer-facing English shortcut phrases
2. System-compatible XML export
3. System-compatible CSV export

## Required Inputs

Collect or infer only the minimum needed:

- product or series name
- product type or SKU list
- ingredient direction
- core B2B selling points
- customization scope
- target buyer type
- target market
- requested scenes
- requested export format: XML, CSV, or both

If key facts are missing, state clearly:

`当前信息不足，不能直接确认。`

## Phrase Writing Rules

All buyer-facing phrases must:

- stay B2B, not retail
- emphasize OEM, ODM, private label, packaging customization, sample support, factory supply, or launch support when relevant
- avoid invented prices, lead times, certifications, test data, customer cases, or order results
- avoid medical, treatment, disease, or guaranteed-result claims
- end with a simple open question that is easy for the buyer to answer
- stay within 800 visible characters per shortcut whenever exporting to the final library
- prefer short sentences, more line breaks, and less complex grammar
- emojis may be used sparingly when they help the shortcut feel more natural in chat

For market-trend or platform-data topics:

- do not invent Amazon sales, Google search heat, TikTok trend data, or ranking results
- use real-time verified data when available
- if no current data has been checked, use only conservative trend wording
- default market-outlook phrasing can be based on 2025 and the most recent 2026 trend direction rather than real-time updates
- present trend direction and commercial logic first; do not force exact numbers unless they have been checked

## Display Format Rule

Use this structure for every shortcut phrase:

1. one short Chinese title line
2. one blank line
3. English buyer-facing text only

Do not add:

- a second Chinese summary line
- a long Chinese explanation paragraph
- mixed Chinese and English inside the buyer-facing body

## Common Block Rule

Place the common block at the very front of the library.

Merge common quick replies and objection handling into one group.

The common group should preferably include:

- 首次回复
- 服务介绍
- 公司介绍
- 分享好评
- 生产视频
- 客户到访
- 目录推荐
- 定制服务
- 样品推进
- MOQ说明
- 价格分享
- 价格异议
- MOQ异议
- 交期异议
- 跟进回复
- 成交推进

## Series Block Rule

For each product series, build a complete communication block before the buyer commits to one exact SKU.

Each series should preferably include:

- 系列介绍
- 服务介绍
- 系列亮点
- 公司介绍
- 市场前景
- 分享好评
- 生产视频
- 客户到访
- 单品介绍

Series topic expectations:

- `系列亮点` should be a direct, summary-style, professional explanation of formula logic, cosmetic benefits, commercial structure and market fit
- `市场前景` should present trend direction based on 2025 and the most recent 2026 platform signals, not as a live real-time report by default

Purpose:

- keep the conversation active before the buyer locks onto one product
- give the salesperson several safe angles to continue the discussion
- move naturally from general interest to sample, MOQ, packaging, or quotation discussion

## Special Merge Rule

If the source files contain repeated or near-duplicate SKU groups, merge them into the main series when that structure is more practical for buyer communication.

Current fixed rule:

- duplicate turmeric cleansing mousse content should be merged into `姜黄13件套系列`
- do not keep a separate duplicate turmeric cleansing mousse group

## Ending Question Rule

Every buyer-facing phrase should end with a simple open question.

Good examples:

- Which product in this range would you like to look at first?
- Would you like me to recommend the best starter products for your market?
- Which market are you targeting first?
- Would you prefer a faster private label launch or a more customized route?

Avoid:

- broad questions that are hard to answer
- yes-or-no endings that kill the conversation

## XML Export Rule

For system-import XML, use this exact structure:

```xml
<?xml version="1.0" encoding="utf-8"?>
<xparam>
  <item>
    <sCode><![CDATA[]]></sCode>
    <sText><![CDATA[首次回复

Hello, thank you for your interest in our product.]]></sText>
    <sGroupName><![CDATA[姜黄13件套系列]]></sGroupName>
    <sPicUrl><![CDATA[]]></sPicUrl>
  </item>
</xparam>
```

Hard rules:

- root must be `xparam`
- each phrase must be inside `item`
- each `item` must contain only `sCode`, `sText`, `sGroupName`, `sPicUrl`
- put the full visible content inside `sText`
- do not use custom fields such as `summary`, `scene`, `cnText`, `enText`, or `groupName`
- keep text inside CDATA
- save the real file as UTF-8 with BOM

## CSV Export Rule

For CSV, use this exact header:

```text
快捷短语编码,快捷短语,快捷短语分组,快捷短语图片
```

Hard rules:

- keep the full visible phrase content only in `快捷短语`
- use the same short-Chinese-title plus English-body pattern
- put the group name in `快捷短语分组`
- leave `快捷短语编码` and `快捷短语图片` empty unless the user provides values

## Compatibility Diagnosis Rule

When the user says an XML imports but shows no content, check in this order:

1. whether the file uses `sText`
2. whether the file uses `sGroupName`
3. whether the root is `xparam`
4. whether each phrase is inside `item`
5. whether unsupported custom fields were used instead of system fields
6. whether the file was saved as UTF-8 with BOM

Most common cause:

- user-generated XML used custom fields like `summary`, `scene`, `cnText`, `enText`, `groupName`
- system expects `sCode`, `sText`, `sGroupName`, `sPicUrl`

## Default Workflow

1. Understand the product or series list.
2. Merge duplicated content when needed.
3. Put the common phrase block first.
4. Write buyer-facing English phrases with one short Chinese title only.
5. Keep every body pure English and end with a simple open question.
6. Build XML or CSV in the exact import structure.
7. Compare with a known-good export if compatibility is in doubt.
8. Remind the user to test the import on another account.

## Validation Checklist

Before finalizing, check:

1. Is the common block at the front
2. Is there only one short Chinese title before each phrase
3. Is the buyer-facing body all English
4. Do repeated turmeric cleansing mousse items get merged into `姜黄13件套系列`
5. Does XML use `sText` and `sGroupName`
6. Does CSV use the exact 4-column header
7. Are compliance-sensitive claims avoided
8. Is manual review still required before external use

## Safety Rules

- Do not invent price, lead time, stock, certificates, test results, customer feedback, or market performance
- Do not make medical or guaranteed-effect claims
- Do not promise documents unless the user confirmed them
- Keep customer-facing content professional and conservative

Always remind:

`请在外部发布或发送客户前进行人工审核，尤其是价格、交期、认证、功效和法规相关内容。`
