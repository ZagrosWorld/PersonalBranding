---
tags: [ai-engineer, agents, verification, enterprise, agent-identity, browser-agents, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 07
parent: Agents in Production
videos: 10
notebook: 1d3b6cd3-59db-4974-a920-f0e008fed1ff
updated: 2026-11-07
---

# Enterprise Agent Projects & Verification

## TL;DR
- Code generation is cheap, so the bottleneck moves to specification and verification. "Done" means done with evidence.
- Put the feedback contract inside the agent loop: static analysis, CLI verifiers and detailed error messages let agents self-heal.
- Split multi-day monolithic runs into bounded sessions. Grant autonomy progressively as the agent earns trust.
- Replace kitchen-sink API keys with token exchange, scoped identities and policy-backed HITL.
- Browser and perception agents: use deterministic code for the mechanics and the model only for what needs eyes and judgment. "If my agent works 50% of the time, it doesn't work at all."

## Talk notes

| Date | Talk | Speaker(s) |
|---|---|---|
| 2026-05-28 | [[Most Enterprise Agentic Projects Are Doomed, Here's Why\|Most Enterprise Agentic Projects Are Doomed, Here's Why]] | Jess Grogan-Avignon, Jack Wang |
| 2026-07-20 | [[In the Land of AI Agents, the Verifiers Are King\|In the Land of AI Agents, the Verifiers Are King]] | Tariq Shaukat |
| 2026-07-20 | [[It's 10pm. Do You Know Where Your Agents Are\|It's 10pm. Do You Know Where Your Agents Are?]] | Kim Maida |
| 2026-08-12 | [[Designing Agents (The Floor Is the Frontier)\|Designing Agents (The Floor Is the Frontier)]] | Ben Hylak |
| 2026-08-14 | [[The Dark Arts of Web Automation - Teaching Agents to Use Websites Like Humans\|The Dark Arts of Web Automation: Teaching Agents to Use Websites Like Humans]] | Corey Gallon |
| 2026-10-11 | [[Build with Perception Agents\|Build with Perception Agents]] | Emile Baizel, Shruti Arora |
| 2026-10-11 | [[SonarQube + OpenAI - Agentic Development\|SonarQube + OpenAI: Agentic Development]] | Killian Carlsen-Phelan, Tony (OpenAI Codex deployment engineering; intro, first name only) |
| 2026-10-14 | [[Paving the Road to Production - Governed Enterprise AI Agents\|Paving the Road to Production: Governed Enterprise AI Agents]] | Harish Gaggar |
| 2026-10-18 | [[Teach Your Agent to Prove It's Done\|Teach Your Agent to Prove It's Done]] | Nick Nisi, Zack Proser |
| 2026-10-30 | [[Your AI Agent Starts Every Session Like a New Hire\|Your AI Agent Starts Every Session Like a New Hire]] | Killian Carlsen-Phelan |

## Key ideas
1. **Verification is the bottleneck.** Related: [[AI Code Review]], [[Code Quality & Autonomy]], [[Trust in Software Factories]].
2. **Bounded sessions and progressive autonomy.** Related: [[Parallel & Long-Running Agents]], [[Agent Maturity & Leadership]].
3. **Agent identity and scoped access.** Related: [[Identity & AI UX]], [[GTM & Event-Driven Agents]], [[Agentic & Code Security]].
4. **Hybrid browser and perception agents.** Related: [[Browser Agents & Agent-Ready Web]], [[OpenAI Codex & Computer Use]].

```mermaid
flowchart LR
  SPEC[Spec + context + constraints] --> AG[Agent session, bounded]
  AG --> V{Verifier: static analysis / CLI / tests}
  V -->|detailed errors| AG
  V -->|evidence| DONE[Done]
  AG -->|token exchange, scoped| API[Enterprise APIs]
  DONE --> LM[(Living memory: runtime signals)] --> SPEC
```

## Per-video notes
> Speakers and dates come from YouTube metadata. Gemini's section titles and speakers were unreliable (e.g. "Nick Ni", "Tariq Sha"), so sections were matched to videos by content. Inferred matches are marked.

### [Most Enterprise Agentic Projects Are Doomed, Here's Why](https://www.youtube.com/watch?v=AGkzpxMdPn8)
- **Speakers:** Jess Grogan-Avignon & Jack Wang (Accenture) · **Date:** 2026-05-28
- Inferred match. Delivery as deposits into, or withdrawals from, a stakeholder "trust account".
- Progressive autonomy, because agent behavior is emergent.
- "Living memory": runtime signals of actual behavior vs. intent.
- Shipping day is the start, not the finish. Five tensions: speed, value, trust, moat and feedback loops.
- **Keywords:** progressive autonomy, living memory

### [It's 10pm. Do You Know Where Your Agents Are?](https://www.youtube.com/watch?v=I3znWC3MEXM)
- **Speaker:** Kim Maida (Keycard) · **Date:** 2026-07-20
- Kitchen-sink API keys let agents take dangerous, unintended actions such as deleting databases or renewing certificates.
- Use open standards, token exchange and policy-backed HITL. This works across off-the-shelf agents, CLIs, MCP servers and gateways.
- **Keywords:** token exchange, agent identity

### [In the Land of AI Agents, the Verifiers Are King](https://www.youtube.com/watch?v=VrpEyglYgeU)
- **Speaker:** Tariq Shaukat (Sonar) · **Date:** 2026-07-20
- The enterprise fear is that AI generates tech debt faster than code.
- AC/DC (Agent-Centric Development Cycle): guide, verify, solve. Up to a 92% reduction in issues (speaker figure).
- **Keywords:** AC/DC, verification, tech debt

### [Designing Agents (The Floor Is the Frontier)](https://www.youtube.com/watch?v=jHMiYtjoJfA)
- **Speaker:** Ben Hylak (Raindrop) · **Date:** 2026-08-12
- Inferred match ("raising the floor"). True continual learning is rare in practice.
- Find unknown production issues and track when each started and how many users it hits. Prefer tractable signals over heavy theory.
- **Keywords:** raising the floor, production signals

### [The Dark Arts of Web Automation: Teaching Agents to Use Websites Like Humans](https://www.youtube.com/watch?v=26RtyAm9y_Q)
- **Speaker:** Corey Gallon (Rexmore) · **Date:** 2026-08-14
- Inferred match. Deterministic code drives clicks and iframes; the LLM only interprets fuzzy visuals.
- A model round-trip on every click burns the clock until sessions expire. Write successful paths down as code or skills.
- Run only on owned infrastructure and accounts.
- **Keywords:** browser automation, hybrid control

### [Build with Perception Agents](https://www.youtube.com/watch?v=ZGzthw4BZiA)
- **Speakers:** Emile Baizel & Shruti Arora (Amazon AGI Lab) · **Date:** 2026-10-11
- Inferred match. Agents perceive browsers, mobile and desktop screens.
- "If my agent works 50% of the time, it doesn't work at all" (customer quote). Uses simulated environments and RL for unfamiliar screens.
- **Keywords:** perception agents, computer use, RL

### [SonarQube + OpenAI: Agentic Development](https://www.youtube.com/watch?v=bI8WyG9YB0I)
- **Speaker:** Killian Carlsen-Phelan (Sonar), with the OpenAI Codex team per Gemini · **Date:** 2026-10-11
- Three claims: "done" means done with evidence; containment isn't correctness; the feedback contract belongs inside the loop.
- Failure modes: incomplete context, local fixes that break global invariants, and generated-test issues.
- Intercept secrets before they reach the model.
- **Keywords:** feedback contract, Codex

### [Paving the Road to Production: Governed Enterprise AI Agents](https://www.youtube.com/watch?v=tZycGA_Fbfo)
- **Speaker:** Harish Gaggar (Credit Karma) · **Date:** 2026-10-14
- Not clearly covered in the notebook answer.

### [Teach Your Agent to Prove It's Done](https://www.youtube.com/watch?v=q4WC4TowkBo)
- **Speakers:** Nick Nisi & Zack Proser (WorkOS) · **Date:** 2026-10-18
- If an agent can verify its own work, nothing else matters.
- Split 3–4-day runs into bounded sessions. Centralize verification in a web service or CLI verifier.
- Detailed error messages enable self-healing.
- **Keywords:** self-verification, bounded sessions

### [Your AI Agent Starts Every Session Like a New Hire](https://www.youtube.com/watch?v=8vDzncmzxyg)
- **Speaker:** Killian Carlsen-Phelan (Sonar) · **Date:** 2026-10-30
- Every session starts blind to project conventions.
- 96% of developers don't fully trust AI code, yet fewer than half verify it before pushing (cited figures).
- Sonar's verification tooling ("Sonar Vortex" in Gemini's transcription) reports 36% fewer refactoring tokens and 44% fewer outages (vendor figures).
- **Keywords:** static analysis, guardrails

## Shared themes and disagreements
- **Shared:** verification, task decomposition, and humans as harness managers.
- **Disagreement:** API- and code-centric agents vs. screen-perception agents for API-less enterprise work. Also full autonomy vs. hybrid deterministic control.

## Glossary
| Term | Definition |
|---|---|
| AC/DC | Agent-Centric Development Cycle: guide, verify, solve |
| Progressive autonomy | Expanding agent independence as it proves reliable |
| Living memory | Accumulated runtime signals that inform the next iteration |
| Token exchange | Trading one security token for another, narrower one (RFC 8693) |
| Feedback contract | Verification signals delivered inside the agent loop |

## Background and context
- OAuth 2.0 Token Exchange (RFC 8693) defines an HTTP/JSON Security Token Service protocol for getting tokens from authorization servers, including impersonation and delegation. A service can trade a token it received for one more narrowly scoped for a downstream service ([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html)).
- With delegation, the JWT `act` claim identifies the acting party, so an agent keeps its own identity while acting for a user. The RFC suggests scope limits and short lifetimes to curb abuse of delegated rights ([RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html)).

## References
- Videos: [AGkzpxMdPn8](https://www.youtube.com/watch?v=AGkzpxMdPn8) · [I3znWC3MEXM](https://www.youtube.com/watch?v=I3znWC3MEXM) · [VrpEyglYgeU](https://www.youtube.com/watch?v=VrpEyglYgeU) · [jHMiYtjoJfA](https://www.youtube.com/watch?v=jHMiYtjoJfA) · [26RtyAm9y_Q](https://www.youtube.com/watch?v=26RtyAm9y_Q) · [ZGzthw4BZiA](https://www.youtube.com/watch?v=ZGzthw4BZiA) · [bI8WyG9YB0I](https://www.youtube.com/watch?v=bI8WyG9YB0I) · [tZycGA_Fbfo](https://www.youtube.com/watch?v=tZycGA_Fbfo) · [q4WC4TowkBo](https://www.youtube.com/watch?v=q4WC4TowkBo) · [8vDzncmzxyg](https://www.youtube.com/watch?v=8vDzncmzxyg)
- https://www.rfc-editor.org/rfc/rfc8693.html
- Gemini notebook `1d3b6cd3-59db-4974-a920-f0e008fed1ff`
- Index: [[README]]
