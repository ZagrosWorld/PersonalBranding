---
tags: [agent-skills, progressive-disclosure, paperclip, evals, ai-engineer, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 82
parent: Context Engineering & Prompting
videos: 11
notebook: cd54acad-4bee-42d0-b61b-e048cc30a123
updated: 2026-11-04
---

# Agent Skills

## TL;DR
- **Skills are folders of instructions and scripts.** Progressive disclosure loads metadata first and the full skill on demand.
- **Prompts = who, tools = what, skills = how.** Skills are versioned contracts. "Skills without evals are wishful thinking" (FactSet).
- **Skills vs. MCP:** MCP provides actions; skills say how to think.
- **Paperclip:** an open-source human control plane, with org charts of agent employees and QA/approval gates.
- **Self-improving orgs (Runlayer):** skills narrow the search space; MCP gateway plus a central knowledge base.
- **Skills at scale (WorkOS):** DRY for agents, also used by recruiting and content teams.
- 7 of 11 talks covered (2 inferred), 4 skipped.

## Key ideas

### 1. Progressive disclosure
Related: [[Skill Scaling & Task Separation]].

### 2. Skills plus MCP
Related: [[MCP Registries, Gateways & Future]].

### 3. Evals for skills
Related: [[Prompt Engineering & DSPy]].

### 4. Agent organizations
Related: [[Multi-Agent Architectures]].

```mermaid
flowchart LR
  M[Skill metadata in context] -->|relevant?| F[Load full SKILL.md + scripts]
  F --> A[Agent executes]
  A -->|eval| E[Evals per model version]
  A -->|insights| KB[Central knowledge base] --> M
```

## Shared themes and disagreements
- **Shared:**
  - Skills as first-class features.
  - Progressive disclosure.
  - Governance and evals.
- **Disagreement: central vs. local skills.** Team experimentation vs. enterprise sync with PII/injection checks.
- **Disagreement: scope.** Coding playbooks vs. non-technical org use.

## Per-video notes
> Speakers and dates come from the metadata. Gemini spellings: "Yogi" = Yogendra Miraje, "Dota" = Dotta Bippa, "Rafal" = Rafal Wilinski, "Run Layer" = Runlayer, "Nick Nissi & Zach Proer, Work OS" = Nick Nisi & Zack Proser, WorkOS.

### [Paperclip: Open Source Human Control Plane for AI Labor — Dotta Bippa](https://www.youtube.com/watch?v=h403btjldDQ)
- **Speaker:** not named in the metadata · **Date:** 2026-04-15
- Open-source orchestrator, a human control plane.
- Agent org chart (CEO, CTO, coders).
- Issue → CEO → sub-agents; Remotion skills.
- QA loops and human approval gates.
- **Keywords:** Paperclip

### [Skill Issue: How We Used AI to Make Agents Actually Good at Supabase](https://www.youtube.com/watch?v=GmAQKINjv1E)
- **Speaker:** Pedro Rodrigues, Supabase · **Date:** 2026-05-04
- Skills are folders of instructions plus scripts.
- Progressive disclosure.
- Manual build, then evals.
- Changes behavior, e.g. security invoker.
- **Keywords:** Supabase skills

### [Full Walkthrough: Writing & Using Skills](https://www.youtube.com/watch?v=pFsfax19yOM)
- **Speakers:** Nick Nisi and Zack Proser · **Date:** 2026-05-06
- DRY for agents.
- Recruiting reports, blog/CMS.
- Sub-agents for separate context.
- TypeScript scripts in skill folders.
- **Keywords:** skills at scale

### [Building Great Agent Skills: The Missing Manual](https://www.youtube.com/watch?v=UNzCG3lw6O0)
- **Speaker:** not named in the metadata · **Date:** 2026-06-29
- Match inferred (Gemini §7).
- Prune skills to be minimal.
- Compared with "superpowers".
- Checklists for triggers; escape skill hell.
- **Keywords:** skill hell

### [Skills are the New SDKs](https://www.youtube.com/watch?v=LC3-P7v3yoI)
- **Speaker:** Elvin Aghammadzada, DataRobot · **Date:** 2026-07-19
- Match inferred (Gemini §3; low confidence).
- Cross-platform (Claude, Cursor, Codex).
- MCP = actions; skills = how to think.
- **Keywords:** skills vs MCP

### [Skills are new features: Building Skill-Centric Harness](https://www.youtube.com/watch?v=7jjudsEhBtM)
- **Speaker:** Yogendra Miraje, FactSet · **Date:** 2026-07-29
- Prompts who, tools what, skills how.
- Versioned contracts tied to models.
- Skills without evals are wishful thinking.
- 10+ skills need allow-lists and validation.
- **Keywords:** skill-centric

### How long can your skills be before your agent forgets what you told it? ([video](https://www.youtube.com/watch?v=XzJD1bvXKjs))
- **Speaker:** Laurie Voss, Arize AI · **Date:** 2026-09-09
- Not covered in Gemini's answer (title only).

### Long-Horizon Agents Need Experiments, Not Just Prompts ([video](https://www.youtube.com/watch?v=x4e5O9zN0TE))
- **Speaker:** Erina Karati · **Date:** 2026-09-26
- Not covered in Gemini's answer (title only).

### [From 36% to 100%: How Self-Improving Agents Write Their Own Skills](https://www.youtube.com/watch?v=u-o0sW9nwmk)
- **Speaker:** Rafal Wilinski, Runlayer · **Date:** 2026-10-07
- Organizational flywheel.
- Long horizons lead to rabbit holes.
- Skills narrow the search space.
- Skills plus MCP gateway plus knowledge base.
- **Keywords:** self-improving

### How a Remote Company Builds AI Fluency ([video](https://www.youtube.com/watch?v=3XI90A3ENSg))
- **Speaker:** Em Shreve, Automattic · **Date:** 2026-10-08
- Not covered in Gemini's answer (title only).

### Why Bigger Context Windows Won't Save Your Agent ([video](https://www.youtube.com/watch?v=DrfyORO8RqA))
- **Speaker:** Elizabeth Fuentes Leone, AWS · **Date:** 2026-10-08
- Not covered in Gemini's answer (title only).

## Glossary
| Term | Definition |
|---|---|
| Skill | Folder of instructions/scripts loaded on demand |
| Progressive disclosure | Load metadata first, details later |
| Paperclip | Open-source agent org orchestrator |
| Skill hell | Bloated, conflicting skill sets |
| DRY | Don't repeat yourself |

## Background and context
- Context engineering focuses on managing the non-prompt and prompt contexts supplied to a GenAI model, such as system instructions and metadata ([source](https://en.wikipedia.org/wiki/Prompt_engineering)).

## References
- Videos linked above (11).
- https://en.wikipedia.org/wiki/Prompt_engineering
- Gemini notebook `cd54acad-4bee-42d0-b61b-e048cc30a123` (Nabat account)
- Index: [[README]]
