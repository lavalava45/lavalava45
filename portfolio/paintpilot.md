# 05 — PaintPilot: AI-Driven Photoshop Workflows

**Focus:** professional application integration, visual feedback, editable artwork, and execution safeguards.

## Problem

One-shot generated images are not the same as an editable design workflow. Professional creative work often requires layer-level control, repeated visual inspection, local correction, and recovery when an operation fails.

## Approach

[PaintPilot](https://github.com/lavalava45/paintpilot-mcp) is an independently maintained open-source MCP bridge for Adobe Photoshop on Windows. It explores direct AI-agent use of real Photoshop tools and layers instead of replacing the whole creative workflow with an image-generation prompt.

- Plan the scene and break it into meaningful artistic operations.
- Use stable document and layer targets for tool execution.
- Inspect actual visual results and correct local features iteratively.
- Keep guarded operations within execution and evidence boundaries, with reversible steps where supported.
- Distinguish confirmed effects from uncertain operations before proceeding.

## Public evidence

| Resource | What it shows |
| --- | --- |
| [Project repository](https://github.com/lavalava45/paintpilot-mcp) | Implementation, documentation, licensing, and project limitations. |
| [Technical architecture](https://github.com/lavalava45/paintpilot-mcp/blob/digital-painting/docs/architecture.md) | Integration structure and execution responsibilities. |
| [Recorded painting demonstration](https://github.com/lavalava45/paintpilot-mcp/blob/digital-painting/docs/showcase.md) | A curated recording of actual agent-driven Photoshop operations, with source-process and editing notes. |
| [Painting profiles](https://github.com/lavalava45/paintpilot-mcp/blob/digital-painting/docs/en/painting-profiles.md) | Guarded workflows, scope, and practical limitations. |
| [Development roadmap](https://github.com/lavalava45/paintpilot-mcp/blob/digital-painting/docs/PAINTING-ROADMAP.md) | Ongoing engineering and artistic acceptance work. |

## Status and limitations

PaintPilot is an experimental Developer Preview requiring a separately installed Photoshop application. The complex painting profile is human-in-the-loop and may stop at safeguards or fail to finish a composition. The published demo is edited from a longer process, not a guarantee of unattended professional-quality delivery.

**My role:** directing the project's architecture and artistic workflow requirements, coordinating AI-assisted development, testing the integration, and evaluating results in actual creative workflows. PaintPilot is not affiliated with or endorsed by Adobe.

[Back to profile and case studies](https://github.com/lavalava45)
