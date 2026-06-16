# CRM Safety Rules

## Absolute Prohibitions

Do not:

- Send messages.
- Submit forms.
- Claim public pool customers.
- Transfer customers.
- Change customer owner.
- Delete customers.
- Merge customers.
- Edit customer information.
- Create new OKKI customers.
- Click Send, Submit, Claim, Transfer, Delete, Merge, Change Owner, Save, Confirm, or any equivalent action button.

## Read-Only Allowed Actions

Allowed:

- Read Alibaba Inquiry data from the last 7 days.
- Read Alibaba TM data from the last 7 days.
- Search OKKI by email, phone, WhatsApp, company name, or customer name.
- Read ownership status.
- Read private customer follow-up notes and conversation history.
- Record public pool, colleague-owned, not found, and ambiguous status.

## Ownership Boundaries

Private customer:

- OKKI owner is the current user or the user's own sales account.
- Allowed to review follow-up history.
- Generate follow-up suggestions only.

Public pool customer:

- OKKI shows no owner or public pool status.
- Record as public pool.
- Suggest whether manual claim may be considered.
- Never claim automatically.

Colleague-owned customer:

- OKKI shows another owner.
- Record owner and stop deeper review.
- Do not generate direct outreach text.

Not found:

- Record as not found.
- Suggest manual new customer creation if appropriate.
- Never create automatically.

Ambiguous match:

- Stop and mark manual review.
- Do not choose a customer silently.

## Stop Conditions

Stop and report if:

- Alibaba page repeatedly fails to load.
- OKKI search result is ambiguous.
- Multiple customers share the same email or phone.
- OKKI asks for ownership change.
- OKKI shows colleague-owned customer.
- Any page asks to submit, send, claim, merge, delete, transfer, or change owner.
- Customer information is insufficient for matching.
