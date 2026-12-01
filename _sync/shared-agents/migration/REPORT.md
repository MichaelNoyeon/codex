# Skill 迁移报告

扫描为静态路径/依赖检查，不代表功能或安全审计通过。原件未修改。

credentials.md 已人工核查为使用说明，未发现其中含有实际凭证值。平台登录仍须逐机完成。

同名 workctl 优先保留 D:/CODEX/skills 版本；其他版本未删除。嵌套 workctl-operator 提取为独立 Skill。系统/插件托管 Skills 不复制，由各客户端安装。

|Skill|状态|位置|待处理|
|---|---|---|---|
|agent-browser-clawdbot|NEEDS_SETUP|migration/catalog/agent-browser-clawdbot|absolute-path|
|ai-seo|NEEDS_SETUP|migration/catalog/ai-seo|absolute-path|
|aihot|NEEDS_SETUP|migration/catalog/aihot|absolute-path, external-integration|
|alibaba-beauty-b2b-hero-image|NEEDS_SETUP|migration/catalog/alibaba-beauty-b2b-hero-image|absolute-path, external-integration|
|alibaba-buyer-background-check|NEEDS_SETUP|migration/catalog/alibaba-buyer-background-check|absolute-path|
|alibaba-cosmetic-competitor-analysis|NEEDS_SETUP|migration/catalog/alibaba-cosmetic-competitor-analysis|absolute-path|
|alibaba-detail-page-rules|NEEDS_SETUP|migration/catalog/alibaba-detail-page-rules|absolute-path|
|alibaba-okki-weekly-lead-audit|READY_FOR_CLIENT_TEST|.rulesync/skills/alibaba-okki-weekly-lead-audit|客户端读取验证|
|analytics|NEEDS_SETUP|migration/catalog/analytics|absolute-path, external-integration|
|canva-label-prepress|NEEDS_SETUP|migration/catalog/canva-label-prepress|external-integration|
|cold-email|READY_FOR_CLIENT_TEST|.rulesync/skills/cold-email|客户端读取验证|
|competitor-profiling|NEEDS_SETUP|migration/catalog/competitor-profiling|absolute-path, external-integration|
|content-strategy|NEEDS_SETUP|migration/catalog/content-strategy|absolute-path|
|copywriting|NEEDS_SETUP|migration/catalog/copywriting|absolute-path|
|cosmetic-label-prepress-layout|NEEDS_SETUP|migration/catalog/cosmetic-label-prepress-layout|absolute-path, external-integration|
|cosmetics-cpsr-compliance|READY_FOR_CLIENT_TEST|.rulesync/skills/cosmetics-cpsr-compliance|客户端读取验证|
|cro|NEEDS_SETUP|migration/catalog/cro|absolute-path|
|customer-research|NEEDS_SETUP|migration/catalog/customer-research|absolute-path, external-integration|
|e-commerce-find-skills|NEEDS_SETUP|migration/catalog/e-commerce-find-skills|absolute-path, external-integration|
|emails|NEEDS_SETUP|migration/catalog/emails|external-integration|
|eu-cosmetic-label-localization|READY_FOR_CLIENT_TEST|.rulesync/skills/eu-cosmetic-label-localization|客户端读取验证|
|facebook-page-management|READY_FOR_CLIENT_TEST|.rulesync/skills/facebook-page-management|客户端读取验证|
|hv-analysis|NEEDS_SETUP|migration/catalog/hv-analysis|runtime-dependency, absolute-path|
|icbu-beauty-detail-page|NEEDS_SETUP|migration/catalog/icbu-beauty-detail-page|absolute-path|
|international-cosmetic-compliance-docs|READY_FOR_CLIENT_TEST|.rulesync/skills/international-cosmetic-compliance-docs|客户端读取验证|
|karpathy-guidelines|NEEDS_SETUP|migration/catalog/karpathy-guidelines|absolute-path|
|khazix-writer|READY_FOR_CLIENT_TEST|.rulesync/skills/khazix-writer|客户端读取验证|
|label-mockup-render-audit|READY_FOR_CLIENT_TEST|.rulesync/skills/label-mockup-render-audit|客户端读取验证|
|label-prepress-designer|NEEDS_SETUP|migration/catalog/label-prepress-designer|runtime-dependency, external-integration|
|linkfox-ai|NEEDS_SETUP|migration/catalog/linkfox-ai|absolute-path, external-integration, runtime-dependency|
|linkfox-amazon-search|NEEDS_SETUP|migration/catalog/linkfox-amazon-search|absolute-path, external-integration, runtime-dependency|
|linkfox-amazon-search-by-image|NEEDS_SETUP|migration/catalog/linkfox-amazon-search-by-image|absolute-path, external-integration, runtime-dependency|
|linkfox-google-trends-keyword|NEEDS_SETUP|migration/catalog/linkfox-google-trends-keyword|absolute-path, external-integration, runtime-dependency|
|linkfox-multimodal-product-similarity|NEEDS_SETUP|migration/catalog/linkfox-multimodal-product-similarity|absolute-path, external-integration, runtime-dependency|
|linkfox-ruiguan-graphic-trademark|NEEDS_SETUP|migration/catalog/linkfox-ruiguan-graphic-trademark|absolute-path, external-integration, runtime-dependency|
|linkfox-ruiguan-text-trademark|NEEDS_SETUP|migration/catalog/linkfox-ruiguan-text-trademark|absolute-path, external-integration, runtime-dependency|
|linkfox-sif-keyword-overview|NEEDS_SETUP|migration/catalog/linkfox-sif-keyword-overview|absolute-path, external-integration, runtime-dependency|
|marketing-brand-playbook|NEEDS_SETUP|migration/catalog/marketing-brand-playbook|absolute-path|
|multi-search-engine|NEEDS_SETUP|migration/catalog/multi-search-engine|absolute-path, external-integration|
|neat-freak|READY_FOR_CLIENT_TEST|.rulesync/skills/neat-freak|客户端读取验证|
|noyeon-accio-daily-review|READY_FOR_CLIENT_TEST|.rulesync/skills/noyeon-accio-daily-review|客户端读取验证|
|noyeon-accio-product-publishing|NEEDS_SETUP|migration/catalog/noyeon-accio-product-publishing|absolute-path, external-integration|
|noyeon-alibaba-b2b-product-selection|NEEDS_SETUP|migration/catalog/noyeon-alibaba-b2b-product-selection|absolute-path, runtime-dependency|
|noyeon-alibaba-ops-dashboard|NEEDS_SETUP|migration/catalog/noyeon-alibaba-ops-dashboard|absolute-path|
|noyeon-shortcut-phrase-production|READY_FOR_CLIENT_TEST|.rulesync/skills/noyeon-shortcut-phrase-production|客户端读取验证|
|ny-structured-detail|NEEDS_SETUP|migration/catalog/ny-structured-detail|absolute-path|
|openai-image-cli|NEEDS_SETUP|migration/catalog/openai-image-cli|absolute-path, external-integration|
|packaging-dieline-prepress|READY_FOR_CLIENT_TEST|.rulesync/skills/packaging-dieline-prepress|客户端读取验证|
|pdf|NEEDS_SETUP|migration/catalog/pdf|absolute-path|
|playwright|NEEDS_SETUP|migration/catalog/playwright|absolute-path, runtime-dependency|
|product-box-dieline-design|NEEDS_SETUP|migration/catalog/product-box-dieline-design|external-integration|
|product-image-upscaler|NEEDS_SETUP|migration/catalog/product-image-upscaler|absolute-path|
|prospecting|NEEDS_SETUP|migration/catalog/prospecting|external-integration|
|sales-enablement|READY_FOR_CLIENT_TEST|.rulesync/skills/sales-enablement|客户端读取验证|
|self-improving-agent|NEEDS_SETUP|migration/catalog/self-improving-agent|absolute-path, runtime-dependency|
|seo|NEEDS_SETUP|migration/catalog/seo|absolute-path|
|seo-audit|NEEDS_SETUP|migration/catalog/seo-audit|absolute-path|
|seo-plan|NEEDS_SETUP|migration/catalog/seo-plan|absolute-path|
|social-media-content-calendar|NEEDS_SETUP|migration/catalog/social-media-content-calendar|absolute-path|
|storage-analyzer|NEEDS_SETUP|migration/catalog/storage-analyzer|absolute-path, runtime-dependency|
|tiktok-short-video|NEEDS_SETUP|migration/catalog/tiktok-short-video|absolute-path|
|web-scraper|NEEDS_SETUP|migration/catalog/web-scraper|absolute-path, external-integration|
|weekly-nyxx-review|READY_FOR_CLIENT_TEST|.rulesync/skills/weekly-nyxx-review|客户端读取验证|
|workctl|NEEDS_SETUP|migration/catalog/workctl|external-integration, absolute-path|
|dws|NEEDS_SETUP|migration/catalog/dws|absolute-path, external-integration, runtime-dependency|
|dingtalk-aicard|NEEDS_SETUP|migration/catalog/dingtalk-aicard|absolute-path, external-integration|
|dingtalk-aisearch|READY_FOR_CLIENT_TEST|.rulesync/skills/dingtalk-aisearch|客户端读取验证|
|dingtalk-aitable|NEEDS_SETUP|migration/catalog/dingtalk-aitable|external-integration, absolute-path, runtime-dependency|
|dingtalk-calendar|NEEDS_SETUP|migration/catalog/dingtalk-calendar|external-integration, runtime-dependency|
|dingtalk-chat|NEEDS_SETUP|migration/catalog/dingtalk-chat|absolute-path, external-integration|
|dingtalk-contact|NEEDS_SETUP|migration/catalog/dingtalk-contact|runtime-dependency|
|dingtalk-doc|NEEDS_SETUP|migration/catalog/dingtalk-doc|absolute-path, external-integration|
|dingtalk-drive|READY_FOR_CLIENT_TEST|.rulesync/skills/dingtalk-drive|客户端读取验证|
|dingtalk-event|NEEDS_SETUP|migration/catalog/dingtalk-event|external-integration|
|dingtalk-mail|NEEDS_SETUP|migration/catalog/dingtalk-mail|absolute-path, external-integration, runtime-dependency|
|dingtalk-minutes|NEEDS_SETUP|migration/catalog/dingtalk-minutes|external-integration, absolute-path, runtime-dependency|
|dingtalk-misc|NEEDS_SETUP|migration/catalog/dingtalk-misc|absolute-path, external-integration, sensitive-filename, runtime-dependency|
|dingtalk-shared|NEEDS_SETUP|migration/catalog/dingtalk-shared|external-integration, absolute-path|
|dingtalk-tag|NEEDS_SETUP|migration/catalog/dingtalk-tag|absolute-path, external-integration|
|dingtalk-todo|NEEDS_SETUP|migration/catalog/dingtalk-todo|external-integration, runtime-dependency|
|dingtalk-wiki|READY_FOR_CLIENT_TEST|.rulesync/skills/dingtalk-wiki|客户端读取验证|
|workctl-operator|NEEDS_SETUP|migration/catalog/workctl-operator|external-integration, absolute-path|
