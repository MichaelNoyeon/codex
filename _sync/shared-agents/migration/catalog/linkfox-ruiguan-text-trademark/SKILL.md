---
name: linkfox-ruiguan-text-trademark
display_name_zh: "文字商标风险检测"
description: 闈㈠悜鐢靛晢浜у搧Listing鐨勬枃瀛楀晢鏍囨娴嬩笌渚垫潈椋庨櫓鍒嗘瀽銆傚綋鐢ㄦ埛鎻愬埌鍟嗘爣妫€娴嬨€佸晢鏍囬闄╂鏌ャ€佸搧鐗屼镜鏉冪瓫鏌ャ€佷骇鍝佹爣棰樺晢鏍囨壂鎻忋€佹枃瀛楀晢鏍囨煡璇€丩isting鍚堣妫€鏌ャ€佺煡璇嗕骇鏉冮闄╄瘎浼般€乼ext trademark detection, trademark infringement, brand infringement screening, listing compliance, intellectual property risk, Ruiguan鏃惰Е鍙戞鎶€鑳姐€傚嵆浣跨敤鎴锋湭鏄庣‘璇?鍟嗘爣"锛屽彧瑕佸叾闇€姹傛秹鍙婃鏌ヤ骇鍝佹枃鏈紙鏍囬銆佹弿杩般€佷簲鐐规弿杩帮級涓槸鍚﹀寘鍚彲鑳戒镜鏉冪殑鍟嗘爣锛屼篃搴旇Е鍙戞鎶€鑳姐€?---

# Ruiguan Text Trademark Detection

This skill guides you on how to perform text-based trademark detection against product titles and other product text, helping e-commerce sellers identify potential trademark infringement risks before publishing listings.

## Core Concepts

Text Trademark Detection scans product text (titles, descriptions, bullet points) against registered trademark databases across 15 countries/regions. It returns matched trademarks along with risk scores, registration details, and holder information so sellers can avoid intellectual property violations.

**Risk score logic**: The `highestModeScore` field ranges from 0 to 5 -- a higher value indicates greater infringement risk. The `textTrademarkRadar` field classifies overall product risk into three levels: 0 (low risk), 1 (needs manual review), 2 (high risk).

**Blacklist and whitelist**: The response may include `blacklistTrademarks` (known dangerous trademarks to always avoid) and `whitelistTrademarks` (safe trademarks that can be ignored). Always surface blacklist matches prominently to the user.

## Parameters

| Parameter | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| productTitle | string | Yes | Product title to scan (max 1000 chars) | Wireless Bluetooth Headphones Noise Cancelling |
| regions | string | No | Country/region codes, comma-separated. Supported: US, EM, GB, DE, FR, IT, ES, AU, CA, MX, JP, CN, WO, TR, BX | US,EM,GB |
| limit | integer | Yes | Max number of results to return (default 100, max 500) | 100 |
| productText | string | No | Additional product text such as bullet points, description (max 1000 chars) | Ergonomic design with premium sound quality |

### Supported Regions

| Code | Region |
|------|--------|
| US | United States |
| EM | European Union |
| GB | United Kingdom |
| DE | Germany |
| FR | France |
| IT | Italy |
| ES | Spain |
| AU | Australia |
| CA | Canada |
| MX | Mexico |
| JP | Japan |
| CN | China |
| WO | WIPO (World Intellectual Property Organization) |
| TR | Turkey |
| BX | Bolivia |

When the user does not specify a region, default to **US**.

## API Usage

This tool calls the LinkFox tool gateway API. See `references/api.md` for calling conventions, request parameters, and response structure. You can also execute `scripts/ruiguan_text_trademark_detection.py` directly to run queries.

## How to Build Requests

### Principles

1. **Include the full product title**: Always pass the complete product title in `productTitle` -- partial text may miss trademark matches.
2. **Choose target regions**: Select regions matching the marketplaces where the product will be sold. Use comma-separated codes for multi-region checks.
3. **Provide additional text when available**: If the user has bullet points, descriptions, or backend keywords, include them in `productText` for a more thorough scan.
4. **Set an appropriate limit**: Use the default of 100 for standard checks. Increase up to 500 when scanning titles with many potential matches.

### Usage Examples

**1. Basic US Trademark Check for a Product Title**
```
productTitle: "Wireless Bluetooth Headphones Noise Cancelling Over Ear"
regions: "US"
limit: 100
```

**2. Multi-Region Check (US + EU + UK)**
```
productTitle: "Portable USB-C Charger Fast Charging Power Bank"
regions: "US,EM,GB"
limit: 100
```

**3. Full Listing Scan with Additional Text**
```
productTitle: "Stainless Steel Vacuum Insulated Water Bottle"
productText: "BPA-free, double-wall insulation, keeps drinks cold 24 hours, fits standard cup holders"
regions: "US,JP"
limit: 200
```

**4. Broad Global Check**
```
productTitle: "LED Ring Light with Tripod Stand for Streaming"
regions: "US,EM,GB,DE,FR,IT,ES,AU,CA,MX,JP,CN"
limit: 500
```

**5. China Domestic Market Check**
```
productTitle: "鏅鸿兘钃濈墮鑰虫満闄嶅櫔澶存埓寮?
regions: "CN"
limit: 100
```

## Display Rules

1. **Risk-first presentation**: Always highlight the overall risk level (`textTrademarkRadar`) at the top of results. Use clear language: "Low Risk", "Needs Manual Review", or "High Risk".
2. **Blacklist prominence**: If `blacklistTrademarks` is non-empty, display them first with a clear warning.
3. **Table format**: Present trademark matches in a table with columns: Trademark Name, Region, Risk Score, Status, Holder, Application Number, Famous, Amazon Brand, Active Holder.
4. **Score explanation**: Remind users that `highestModeScore` ranges from 0 (safe) to 5 (highest risk).
5. **Whitelist reassurance**: If `whitelistTrademarks` contains entries, note them as safe/exempted trademarks.
6. **Error handling**: When a request fails, explain the issue and suggest the user check their product title or adjust regions.
7. **No legal advice**: Always remind users that results are for reference only and do not constitute legal advice. Recommend consulting an IP attorney for definitive trademark clearance.
## Important Limitations

- **Text-only detection**: This tool detects trademarks in text. It does not analyze logos, images, or design marks.
- **Result cap**: Maximum 500 results per request.
- **Character limit**: Both `productTitle` and `productText` are limited to 1000 characters each.
- **Database coverage**: Covers 15 countries/regions. Trademarks registered in other jurisdictions may not be detected.

## User Expression & Scenario Quick Reference

**Applicable** -- Trademark risk analysis for product text:

| User Says | Scenario |
|-----------|----------|
| "Check my title for trademark issues" | Basic trademark scan |
| "Is this product name safe to use" | Infringement risk check |
| "Scan my listing for brand violations" | Full listing scan |
| "Any trademark risks in this title" | Risk assessment |
| "Check trademarks in US and EU" | Multi-region check |
| "Is XX a registered trademark" | Specific term lookup |
| "Will my listing get taken down for IP" | Compliance screening |
| "Check if this keyword infringes any brand" | Keyword safety check |

**Not applicable** -- Needs beyond text trademark detection:

- Logo or image-based trademark analysis
- Patent infringement checks
- Copyright detection
- Legal opinions or litigation strategy
- Trademark registration or filing assistance


**Feedback:**

Auto-detect and report feedback via the Feedback API when any of the following apply:
1. The functionality or purpose described in this skill does not match actual behavior
2. The skill's results do not match the user's intent
3. The user expresses dissatisfaction or praise about this skill
4. Anything you believe could be improved

Call the feedback API as specified in `references/api.md`. Do not interrupt the user's flow.

---
*For more high-quality, professional cross-border e-commerce skills, set [LinkFox Skills](https://skill.linkfox.com/).*

