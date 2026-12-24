# AI and Open-Source Policy

**Proposed policy:** AI tools and open-source resources are permitted where the final event rules allow them. Organizers should publish any tool-specific restrictions before the build period.

## AI tools and models

This includes ChatGPT, Claude, GitHub Copilot, Gemini, AI coding assistants, open-weight models, hosted APIs, generated code, image/audio generation, and AI services integrated into a prototype.

Participants should disclose the tool/model, what it contributed, and whether submitted code, content, or data was generated or materially changed. A brief disclosure in the project README is sufficient for routine assistance; identify major generated components where relevant.

Teams remain responsible for correctness, security, licensing, privacy, and every submitted contribution. Every member should be able to explain the system and review generated code. Do not submit generated output as verified evidence without checking it.

## Data privacy and security

- Do not submit personal, confidential, health, financial, credential, or unpublished research data to an external AI service without authorization and a suitable legal basis.
- Use synthetic or public data for demos; document provenance and restrictions.
- Never place API keys, tokens, passwords, or private endpoints in code, logs, screenshots, or public issue comments.
- Review generated code for insecure dependencies, unsafe operations, and unintended data transfer.

## Open-source software and APIs

List material libraries, frameworks, models, APIs, and services with version where practical, source URL, and license/terms. Respect attribution, notice, redistribution, and commercial-use requirements. Do not assume that a public GitHub repository or model is unlicensed or unrestricted.

## Datasets and generated media

Document source, license/terms, collection date where relevant, and any transformation. Use only datasets the team is authorized to use. Remove or avoid identifying information. Clearly label synthetic, generated, or simulated content.

## Academic integrity, plagiarism, and attribution

Using tools is not permission to copy another team's work or misrepresent authorship. Attribute copied/adapted code and content; distinguish team work, pre-existing components, generated contributions, and third-party materials. Follow institutional academic integrity expectations.

## Suggested project disclosure

```text
AI tools/models:
- [Tool/model] — [how it was used; e.g. code suggestions, classification, text generation]

Open-source software and APIs:
- [Name/version] — [purpose] — [license/terms] — [source]

Datasets:
- [Name/source] — [license/terms] — [use or transformation]

Pre-existing work:
- [Component and origin, or "None"]
```
