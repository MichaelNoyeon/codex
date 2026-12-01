# Factory Media Bank

Use this reference when the HTML detail page needs a required company/factory media proof section.

## Rules

- Prefer approved Alibaba-hosted links only.
- If the user provided real factory video URLs, prefer 1-2 of those first.
- If no real video URL is available, do not invent one. Use approved image-bank assets instead.
- Keep the section Alibaba-safe: plain links, simple linked images, or basic image rows.
- Do not use `script`, `iframe`, tracking code, or unsupported embeds.

## Approved Factory / Company Asset Links

- about us
  - https://sc04.alicdn.com/kf/Hb01618270a1a4fff8ea166dc51692789V/240520191/Hb01618270a1a4fff8ea166dc51692789V.png
- Noyeon Factory8
  - https://sc04.alicdn.com/kf/H9a9cd2aa2d9b4e4b9e01da311caec8cbq/240520191/H9a9cd2aa2d9b4e4b9e01da311caec8cbq.png
- Noyeon Factory7
  - https://sc04.alicdn.com/kf/Hb865cc23adf6446ca18717906dd8f35cd/240520191/Hb865cc23adf6446ca18717906dd8f35cd.png
- Noyeon factory5
  - https://sc04.alicdn.com/kf/H83d805b5ba56347c48712809fe6c09916q/240520191/H83d805b5ba56347c48712809fe6c09916q.png
- Noyeon factory2
  - https://sc04.alicdn.com/kf/Hf212b2ac59b042cab9e430b62eea7570q/240520191/Hf212b2ac59b042cab9e430b62eea7570q.jpg
- Noyeon factory3
  - https://sc04.alicdn.com/kf/Hcfadd31fc248483aa068b0da4108b82dw/240520191/Hcfadd31fc248483aa068b0da4108b82dw.jpg
- company 07
  - https://sc04.alicdn.com/kf/H1f54198171d54a67babf8d459f55692aq/240520191/H1f54198171d54a67babf8d459f55692aq.png
- company information
  - https://sc04.alicdn.com/kf/H2f3d95c3a37a4cf88d470c2e3d436334v/240520191/H2f3d95c3a37a4cf88d470c2e3d436334v.jpg
- about us 2
  - https://sc04.alicdn.com/kf/H88c50eda5fa74c8b97115b2e14d0b8bbP/240520191/H88c50eda5fa74c8b97115b2e14d0b8bbP.png
- company 05
  - https://sc04.alicdn.com/kf/H67f8a7fa0b4a4a0a8020f75dc6fd90cfu/240520191/H67f8a7fa0b4a4a0a8020f75dc6fd90cfu.png
- company 01
  - https://sc04.alicdn.com/kf/Hd63ebabca0ec4c94a9f91c4620020f83z/240520191/Hd63ebabca0ec4c94a9f91c4620020f83z.png
- our company
  - https://sc04.alicdn.com/kf/Hd40dec3d47ea4e2d9490607b2e59456H/240520191/Hd40dec3d47ea4e2d9490607b2e59456H.jpg
- packing and shipping
  - https://sc04.alicdn.com/kf/Had68b175c1de42a4bbb3c3ec1352f784X/240520191/Had68b175c1de42a4bbb3c3ec1352f784X.jpg
- 工厂证书
  - https://sc04.alicdn.com/kf/Hed2436a497d24c0ca10eaba96ac969c5r/240520191/Hed2436a497d24c0ca10eaba96ac969c5r.jpg
- 优势
  - https://sc04.alicdn.com/kf/H9947ffc9bdb54869b0a8078d860ab4e3m/240520191/H9947ffc9bdb54869b0a8078d860ab4e3m.jpg
- QM
  - https://sc04.alicdn.com/kf/H402d16d5164741efa8657fb40f2eb5f8x/240520191/H402d16d5164741efa8657fb40f2eb5f8x.jpg

## Recommended Selection Logic

- Factory overview block: choose 2-3 from `Noyeon Factory8`, `Noyeon Factory7`, `Noyeon factory5`, `Noyeon factory2`, `Noyeon factory3`.
- Company introduction block: choose 1-2 from `about us`, `company 07`, `company information`, `company 05`, `company 01`, `our company`.
- QC / compliance block: prefer `工厂证书`, `QM`, `优势`.
- Supply chain block: use `packing and shipping`.

## Output Requirement

When building the final HTML, explicitly list or render the selected assets under a titled section such as:

- `Factory Media Bank`
- `Factory Video & Image Proof`
- `Factory & Company Visual Proof`

## Automatic Selection Requirement

For each HTML detail page, automatically select the most relevant approved assets based on the module:

- Company introduction: 1 image
- Factory overview: 2 images
- Quality control or laboratory: 1 image
- Certification or document support: 1 image
- Packing and shipping: 1 image when relevant

List the selected asset names and URLs in the final publishing record. Do not reuse the same image more than once in one detail page unless there are not enough relevant approved assets.
