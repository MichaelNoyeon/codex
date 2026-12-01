# System Import Format Notes

## XML

Known-good system export uses:

- root: `xparam`
- child: `item`
- fields:
  - `sCode`
  - `sText`
  - `sGroupName`
  - `sPicUrl`

Do not replace these field names with custom names.

## Visible Text Strategy

For front-end display, keep the `sText` body simple:

1. one short Chinese title
2. one blank line
3. English buyer-facing phrase

Remove:

- extra summary title lines
- long Chinese explanation paragraphs

## CSV

Known-good CSV uses this header:

`快捷短语编码,快捷短语,快捷短语分组,快捷短语图片`

The actual visible content sits in `快捷短语`.

## Troubleshooting

If import succeeds but nothing displays:

- check whether `sText` exists
- check whether the body was written into `sText`
- check whether `sGroupName` exists
- check whether the file used unsupported custom tags
- check UTF-8 BOM
