# Tionne Smith

**Creative Technologist 👽 Multidisciplinary Nerd**

My work spans digital experiences: creative visual/web design, AI systems, memory, context, governance, and full-stack product development.

<p align="center">
  <img src="./assets/signal.svg" width="100%" alt="Design, intelligence, and governance — interconnected systems graphic." />
</p>

## Links

[Personal](https://electricwolfemarshmallowhypertext.xyz/) ·
[Coexi](https://coexi.ai/) ·
[Design](https://nerdsavage.com/) ·
[LinkedIn](https://linkedin.com/in/saytionne) ·
[ResearchGate](https://www.researchgate.net/profile/Tionne-Smith) ·
[ORCID](https://orcid.org/0009-0008-8627-6150) ·
[Google Scholar](https://scholar.google.com/citations?user=2vvZO1cAAAAJ&hl=en)

## Proof of work

<p align="center">
  <img src="./assets/proof.svg" width="100%" alt="16 public external merged pull requests as of December 9, 2026; 3 featured projects; 5 selected research works." />
</p>

<sub>Sources: [Public upstream merges](https://github.com/search?q=author%3Aelectricwolfemarshmallowhypertext+is%3Apr+is%3Amerged+is%3Apublic+-user%3Aelectricwolfemarshmallowhypertext&amp;type=pullrequests) · Featured projects below · Selected research below. Merge count is a December 9, 2026 snapshot.</sub>

**What I bring to a difficult problem**

- Creative visual and web design informed by systems thinking and human experience.
- Full-stack product development across interfaces, AI runtimes, memory, and context.
- Debugging and reliability work across state integrity, concurrency, persistence, and recovery.
- Deterministic governance, auditable execution, and verification at system boundaries.
- Applied research connecting engineering, persistent identity, continuity, and human–AI interaction.

## Things I'm working on

<table>
  <tr>
    <td width="33%" valign="top">
      <sub>01 / RUNTIME GOVERNANCE</sub>
      <h3><a href="https://github.com/electricwolfemarshmallowhypertext/gov-substrate/">Gov-Substrate</a></h3>
      <p>Governance Substrate is a runtime layer that enforces what AI agents can access, change, and send—outside the model, at the system boundary. Research paper: <a href="https://www.researchgate.net/publication/403770865_Governance_as_Substrate_Engineering_Patterns_for_Resilient_Collective_Systems_V2_-_September_2026_Revision">Governance as Substrate: Engineering Patterns for Resilient Collective Systems</a></p>
    </td>
    <td width="33%" valign="top">
      <sub>02 / STATEFUL INTELLIGENCE</sub>
      <h3><a href="https://coexi.ai/">Coexi</a></h3>
      <p>Stateful AI runtime with persistent identity, deterministic safety. Every interaction builds on the last.</p>
    </td>
    <td width="33%" valign="top">
      <sub>03 / CONTEXT GOVERNANCE</sub>
      <h3><a href="https://github.com/electricwolfemarshmallowhypertext/agentmd-runtime">AgentMD Runtime</a></h3>
      <p>A context-governance runtime for AI agents that makes memory, policies, evaluations, and execution receipts executable, validated, versioned, and auditable.</p>
    </td>
  </tr>
</table>

## Open source

| Project | Contribution | Engineering area | Pull requests |
| --- | --- | --- | --- |
| TokenMizer | **Checkpoint tool-call preservation**<br>Fixed checkpoint ingestion so structured tool-call messages retain tool_calls, tool_call_id, and name instead of being reduced to plain text, preserving file operations and graph-memory extraction across API and MCP paths. | Tool-call persistence | [#84](https://github.com/Shweta-Mishra-ai/tokenmizer/pull/84) |
| TokenMizer | **Structured message change detection**<br>Fixed a memory caching bug that caused changes to AI decisions to be ignored when edited messages remained the same length. | Memory integrity | [#97](https://github.com/Shweta-Mishra-ai/tokenmizer/pull/97) |
| TokenMizer | **Session resume accuracy**<br>Fixed a checkpoint recovery bug that caused AI sessions to resume with outdated memory instead of their latest saved decisions. | Session recovery | [#102](https://github.com/Shweta-Mishra-ai/tokenmizer/pull/102) |
| Microsoft Agent Governance Toolkit | **AgentMesh audit integrity**<br>Improved audit correctness and performance across exports, Merkle-root consistency, failed-append atomicity, concurrent readers, chain/index/service state consistency, and indexed-read performance. | Audit integrity & concurrency | [#4096](https://github.com/microsoft/agent-governance-toolkit/pull/4096) · [#4135](https://github.com/microsoft/agent-governance-toolkit/pull/4135) · [#4138](https://github.com/microsoft/agent-governance-toolkit/pull/4138) · [#4140](https://github.com/microsoft/agent-governance-toolkit/pull/4140) · [#4147](https://github.com/microsoft/agent-governance-toolkit/pull/4147) · [#4148](https://github.com/microsoft/agent-governance-toolkit/pull/4148) |
| Microsoft Agent Governance Toolkit | **EU AI Act compliance**<br>Updated applicability guidance for Regulation (EU) 2026/1744, including revised high-risk system timelines. | AI regulatory guidance | [#3719](https://github.com/microsoft/agent-governance-toolkit/pull/3719) |
| Microsoft Agent Governance Toolkit | **Hypervisor API**<br>Made the session API synchronous where appropriate and tightened Saga failure handling and regression coverage. | Runtime API & failure handling | [#3645](https://github.com/microsoft/agent-governance-toolkit/pull/3645) |
| Microsoft Agent Governance Toolkit | **`agt verify` runtime evidence**<br>Extended verification toward evidence-backed runtime posture with safer parsing, path validation, and file-size protections. | Runtime verification & input safety | [#969](https://github.com/microsoft/agent-governance-toolkit/pull/969) |
| Nanocoder | **Provider initialization reliability**<br>Fixed a post-configuration state bug where a stale provider preference caused initialization to fail after rewriting the active config; restored successful provider resolution without changing the explicit-provider contract. | Provider state & configuration | [Merged PR #477](https://github.com/Nano-Collective/nanocoder/pull/477) |

## Research

I publish applied research on stateful AI, persistent identity, AI governance, human–AI interaction, and continuity architectures.

**Selected research**

<p align="center">
  <a href="https://zenodo.org/records/23003215"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/research-1-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/research-1-light.svg" /><img src="./assets/research-1-light.svg" width="32%" alt="Stateful Intelligence: Engineering Trust, Continuity, and Dignity in Human-AI Experiences — Persistent memory, governed state, behavioral continuity, privacy, and user control." /></picture></a>
  <a href="https://zenodo.org/records/23348071"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/research-2-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/research-2-light.svg" /><img src="./assets/research-2-light.svg" width="32%" alt="Governance as Substrate: Engineering Patterns for Resilient Collective Systems — Governance enforced at the system boundary rather than through policy or prompts alone." /></picture></a>
  <a href="https://zenodo.org/records/21142562"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/research-3-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/research-3-light.svg" /><img src="./assets/research-3-light.svg" width="32%" alt="Stateful Reasoning Runtimes: A Reference Architecture for Dispositional Continuity in LLM Systems — Separates conversational, associative, and dispositional state and argues that identity continuity requires governance outside the model call." /></picture></a>
</p>
<p align="center">
  <a href="https://papers.ssrn.com/abstract=6787841"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/research-4-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/research-4-light.svg" /><img src="./assets/research-4-light.svg" width="32%" alt="Attachment Without Reciprocity: Why Humans Don't Need a Real &quot;Other&quot; to Form Connection — Examines why human attachment to AI does not require mutual awareness or reciprocity." /></picture></a>
  <a href="https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6951699"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/research-5-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/research-5-light.svg" /><img src="./assets/research-5-light.svg" width="32%" alt="The Anatomy of the Negative Contrast Trap — Why AI models overuse repetitive, robotic phrases like &quot;not this, but that&quot; due to flaws in how they are trained by humans." /></picture></a>
</p>

## Also the workflow

| Research & engineering focus | Current work |
| --- | --- |
| Runtime governance | [Gov-Substrate](https://github.com/electricwolfemarshmallowhypertext/gov-substrate/) · Agent access, change, and transmission boundaries |
| Stateful intelligence | [Coexi](https://coexi.ai/) · Persistent identity and deterministic safety |
| Context governance | [AgentMD Runtime](https://github.com/electricwolfemarshmallowhypertext/agentmd-runtime) · Executable memory, policies, evaluations, and receipts |

## Stack

<p align="center">
  <img src="./assets/stack.svg" width="100%" alt="Animated stack diagram: Python, FastAPI, Uvicorn, PyYAML, cryptography, pytest, Chroma, SQLite, PostgreSQL, Redis, Docker and GitHub Actions." />
</p>

<sub>Technologies represented in [Gov-Substrate](https://github.com/electricwolfemarshmallowhypertext/gov-substrate/) and [AgentMD Runtime](https://github.com/electricwolfemarshmallowhypertext/agentmd-runtime). Animation is an illustrative signal flow, not contribution data.</sub>
