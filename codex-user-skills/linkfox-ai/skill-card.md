## Description: <br>
LinkFoxAI lets agents call LinkFox AI Open Platform image and video APIs for model replacement, cutouts, image expansion, scene variation, image editing, product image sets, sales videos, image-to-video generation, task polling, and connectivity checks. <br>

This skill is ready for commercial/non-commercial use. <br>

## Publisher: <br>
[linkfox-ai](https://clawhub.ai/user/linkfox-ai) <br>

### License/Terms of Use: <br>
MIT-0 <br>


## Use Case: <br>
Developers and agent users use this skill to create, poll, and retrieve LinkFox AI media-generation tasks from an agent workflow. It is suited for authenticated image and video production workflows that need scripted API calls, upload support, and result handling. <br>

### Deployment Geography for Use: <br>
Global <br>

## Known Risks and Mitigations: <br>
Risk: The skill uses sensitive LinkFox credentials and can make authenticated API calls. <br>
Mitigation: Install only for trusted workflows, provide the minimum required API key, and review generated commands before execution. <br>
Risk: The generic api-call command can invoke broad LinkFox Open Platform endpoints beyond the shortcut commands. <br>
Mitigation: Prefer dedicated media commands when possible and review api-call paths and JSON bodies before running them. <br>
Risk: Prompts, images, uploaded files, and generated media URLs may be sent to or exposed through external LinkFox services. <br>
Mitigation: Do not submit sensitive or regulated media unless authorized, and treat uploaded or generated URLs as externally accessible. <br>
Risk: Media-generation jobs may run for an extended time or time out while queued. <br>
Mitigation: Run long generation tasks in background sessions, use bounded polling timeouts, and preserve task IDs for later status checks. <br>


## Reference(s): <br>
- [AI Image and Video API Reference](references/image-make.md) <br>
- [LinkFox AI Open Platform Access and Error Codes](references/open-platform.md) <br>
- [LinkFox Team API Guide](https://www.linkfox.com/team/api-guide) <br>
- [Ziniao Open Platform](https://open.ziniao.com) <br>
- [API Call Guide - Simple Common Mode](https://open.ziniao.com/docSupport?docId=233) <br>


## Skill Output: <br>
**Output Type(s):** [Shell commands, API Calls, JSON, Markdown, Configuration instructions, Guidance] <br>
**Output Format:** [Markdown guidance with shell commands and JSON API responses] <br>
**Output Parameters:** [1D] <br>
**Other Properties Related to Output:** [May include task IDs, polling status, generated media URLs, refreshed result URLs, and error messages returned by the LinkFox API.] <br>

## Skill Version(s): <br>
1.5.0 (source: server release metadata and artifact _meta.json) <br>

## Ethical Considerations: <br>
Users should evaluate whether this skill is appropriate for their environment, review any generated or modified files before relying on them, and apply their organization's safety, security, and compliance requirements before deployment. <br>
