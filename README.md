# Tionne Smith

**Creative Technologist 👽 Multidisciplinary Nerd**

My work spans digital experiences: creative visual/web design, AI systems, memory, context, governance, and full-stack product development.

## Links

[Personal](https://electricwolfemarshmallowhypertext.xyz/) ·
[Coexi](https://coexi.ai/) ·
[Design](https://nerdsavage.com/) ·
[LinkedIn](https://linkedin.com/in/saytionne) ·
[ResearchGate](https://www.researchgate.net/profile/Tionne-Smith) ·
[ORCID](https://orcid.org/0009-0008-8627-6150) ·
[Google Scholar](https://scholar.google.com/citations?user=2vvZO1cAAAAJ&hl=en)

## Things I'm working on

### [Gov-Substrate](https://github.com/electricwolfemarshmallowhypertext/gov-substrate/)
Governance Substrate is a runtime layer that enforces what AI agents can access, change, and send—outside the model, at the system boundary. Research paper: [Governance as Substrate: Engineering Patterns for Resilient Collective Systems](https://www.researchgate.net/publication/403770865_Governance_as_Substrate_Engineering_Patterns_for_Resilient_Collective_Systems_V2_-_September_2026_Revision) 

### [Coexi](https://coexi.ai/)
Stateful AI runtime with persistent identity, deterministic safety. Every interaction builds on the last. 

### [AgentMD Runtime](https://github.com/electricwolfemarshmallowhypertext/agentmd-runtime)
A context-governance runtime for AI agents that makes memory, policies, evaluations, and execution receipts executable, validated, versioned, and auditable.

## Open source

### TokenMizer

**Checkpoint tool-call preservation**  
Fixed checkpoint ingestion so structured tool-call messages retain tool_calls, tool_call_id, and name instead of being reduced to plain text, preserving file operations and graph-memory extraction across API and MCP paths.  
→ [#84](https://github.com/Shweta-Mishra-ai/tokenmizer/pull/84)

**Structured message change detection**  
Fixed a memory caching bug that caused changes to AI decisions to be ignored when edited messages remained the same length.  
→ [#97](https://github.com/Shweta-Mishra-ai/tokenmizer/pull/97)

**Session resume accuracy**  
Fixed a checkpoint recovery bug that caused AI sessions to resume with outdated memory instead of their latest saved decisions.  
→ [#102](https://github.com/Shweta-Mishra-ai/tokenmizer/pull/102)

### Microsoft Agent Governance Toolkit

**AgentMesh audit integrity**  
Improved audit correctness and performance across exports, Merkle-root consistency, failed-append atomicity, concurrent readers, chain/index/service state consistency, and indexed-read performance.  
→ [#4096](https://github.com/microsoft/agent-governance-toolkit/pull/4096) · [#4135](https://github.com/microsoft/agent-governance-toolkit/pull/4135) · [#4138](https://github.com/microsoft/agent-governance-toolkit/pull/4138) · [#4140](https://github.com/microsoft/agent-governance-toolkit/pull/4140) · [#4147](https://github.com/microsoft/agent-governance-toolkit/pull/4147) · [#4148](https://github.com/microsoft/agent-governance-toolkit/pull/4148)

**EU AI Act compliance**  
Updated applicability guidance for Regulation (EU) 2026/1744, including revised high-risk system timelines.  
→ [#3719](https://github.com/microsoft/agent-governance-toolkit/pull/3719)

**Hypervisor API**  
Made the session API synchronous where appropriate and tightened Saga failure handling and regression coverage.  
→ [#3645](https://github.com/microsoft/agent-governance-toolkit/pull/3645)

**`agt verify` runtime evidence**  
Extended verification toward evidence-backed runtime posture with safer parsing, path validation, and file-size protections.  
→ [#969](https://github.com/microsoft/agent-governance-toolkit/pull/969)

### Nanocoder

**Provider initialization reliability**  
Fixed a post-configuration state bug where a stale provider preference caused initialization to fail after rewriting the active config; restored successful provider resolution without changing the explicit-provider contract.  
→ [Merged PR #477](https://github.com/Nano-Collective/nanocoder/pull/477)

## Research

I publish applied research on stateful AI, persistent identity, AI governance, human–AI interaction, and continuity architectures.

**Selected research**

- [Stateful Intelligence: Engineering Trust, Continuity, and Dignity in Human-AI Experiences](https://zenodo.org/records/23003215)  
  Persistent memory, governed state, behavioral continuity, privacy, and user control.

- [Governance as Substrate: Engineering Patterns for Resilient Collective Systems](https://zenodo.org/records/23348071)  
  Governance enforced at the system boundary rather than through policy or prompts alone.

- [Stateful Reasoning Runtimes: A Reference Architecture for Dispositional Continuity in LLM Systems](https://zenodo.org/records/21142562)  
  Separates conversational, associative, and dispositional state and argues that identity continuity requires governance outside the model call.

- [Attachment Without Reciprocity: Why Humans Don't Need a Real "Other" to Form Connection](https://papers.ssrn.com/abstract=6787841)  
  Examines why human attachment to AI does not require mutual awareness or reciprocity.

- [The Anatomy of the Negative Contrast Trap](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6951699)  
  Why AI models overuse repetitive, robotic phrases like "not this, but that" due to flaws in how they are trained by humans.
