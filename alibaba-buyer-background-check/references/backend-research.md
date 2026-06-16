# Backend Research Workflow

Use this reference when the user asks Codex to use Chrome to retrieve Alibaba backend or OKKI backend information for a buyer lead.

## Allowed Backend Sources

- Alibaba International Station store/backend associated with `https://noyeoncosmetic.en.alibaba.com`
- OKKI backend, if the user is already logged in or provides interactive access

Use Chrome for authenticated backend pages because it can use the user's existing logged-in browser session. Do not ask for or store passwords.

Chrome is the preferred source for backend evidence, but only for read-only collection unless the user explicitly approves a specific write action. If Browser Use security policy rejects Alibaba, OKKI/Xiaoman, Google, or another domain, do not attempt workarounds or repeated retries. Tell the user the domain is blocked by the browser safety layer and request screenshots or copied text from the needed page sections.

## What To Collect

For Alibaba backend:
- Buyer name, company name, country, Alibaba profile URL, registration date, buyer level, customer source, assigned salesperson
- Inquiry content, RFQ/product, quantity, target price, destination, timestamps
- TM/chat conversation records, attachments, product links, quotation status, sample/order history
- Email, phone, WhatsApp, website, social links, and verification status if visible
- Customer tags, follow-up notes, order records, store behavior, and prior contact history

For OKKI backend:
- Contact profile, company profile, email/phone/WhatsApp, website, country, source channel
- Conversation history, email thread, WhatsApp notes, CRM notes, tasks, tags, opportunity stage
- Any prior quotation, sample, order, complaint, or blacklist/duplicate-lead clues

## Handling Backend Evidence

- Treat backend data as private business information. Summarize only what is needed for the buyer investigation.
- Do not expose unrelated customer records encountered during navigation.
- Cross-check backend details against public evidence: company website, Google Maps, LinkedIn, Amazon, TikTok, Instagram, and marketplace traces.
- Record whether each fact came from Alibaba backend, OKKI backend, public web, or user-provided material.

## Suggested Investigation Order

1. List open Chrome tabs and claim the already-open Alibaba or OKKI customer tabs when available.
2. Capture the visible Alibaba buyer identity, country, company, source, registration time, and contact details.
3. Open or inspect the latest Alibaba TM/inquiry and extract concrete purchase intent before doing public research.
4. Inspect OKKI for the same customer and collect email, WhatsApp, notes, opportunity stage, tasks, and prior follow-up.
5. Merge Alibaba and OKKI evidence into an internal evidence summary.
6. Only then perform public research on company, contact, email, phone, address, website, and sales channels.
7. Produce the Chinese report using the normal output format, including "内部证据摘要" and final decision tags.

## Browser Failure Fallback

When Chrome cannot access backend pages:
- If extension/native-host communication fails, tell the user to repair Chrome plugin setup.
- If site security policy blocks the domain, do not retry through another browser surface.
- Ask the user to provide screenshots or copied text for:
  - Alibaba customer detail top card
  - Expanded contact details
  - TM/inquiry conversation
  - Order/sample/quotation history
  - OKKI customer detail page
  - OKKI email/WhatsApp/follow-up records
- Continue the investigation using those screenshots or pasted records as internal evidence.

## Privacy And Safety

- Do not download or export large customer lists unless the user explicitly asks.
- Do not change tags, notes, assignments, quotations, or customer status unless the user explicitly asks for that edit.
- Do not send messages from Alibaba or OKKI unless the user explicitly approves the exact message.
- Do not click buttons that could submit, send, save, assign, transfer, delete, mark status, quote, or create tasks unless the user explicitly asks and confirms the exact action.
