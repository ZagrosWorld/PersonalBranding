---
tags: [ai-engineer, agent-identity, ciba, auth-md, ai-ux, sandboxes, aiDotEngineer-2026]
source: https://www.youtube.com/@aiDotEngineer/videos
batch: 59
parent: Security, Privacy & Governance
videos: 8
notebook: 24250cb8-445d-4144-bd80-df3d77f7e3b2
updated: 2026-11-04
---

# Identity & AI UX

## TL;DR
- **Four pillars of agent identity (Auth0):** know the user, call APIs on their behalf, ask a human before high-risk actions, secure machine-to-machine traffic. **CIBA** lets long-running agents request approval out of band.
- **Identity as accumulated trust**, not a static keycard.
- **Agent-native signup:** signup flows, dashboards and CAPTCHAs block agents; a markdown spec (auth.md, Gemini's "o.md") publishes registration instructions to agents (WorkOS).
- **Sandboxes break at the primitives:** 1,000 overnight agent tasks show filesystem permissions, mounts and browser memory fail first (AWS).
- **AI UX pillars:** trust, clarity, control, transparency, meaningful benefit; blank text boxes overload users.
- **Humans still pick stocks:** AI compresses prep from hours to minutes, but a "no-analyst hedge fund" is unlikely to win.
- **Layered output checks:** a cheap post-generation veto reads output before it ships.
- 1 of 8 talks uncovered (Adi Singh, AgentMail).

## Key ideas

### 1. Delegated identity
Agents act on behalf of users with scoped tokens and human confirmation. Related: [[Auth, Pricing & Securing OpenClaw]].

### 2. Agent-native web
Discoverability and capability declarations for agents. Related: [[Browser Agents & Agent-Ready Web]].

### 3. Harness as chassis
The LLM is the engine; sandboxes, filesystems and feedback loops are the car. Related: [[Agent Sandboxes & Harnesses]].

### 4. UX is the moat
As models commoditize, experience differentiates. Related: [[Agent UX & Missing Layers]].

### 5. Human edge
Divergent views and a mosaic of information remain human work. Related: [[Verifiable AI in Finance & Biology]].

```mermaid
flowchart LR
  AG[Agent] -->|reads auth.md| SVC[Service signup / capabilities]
  AG -->|on-behalf-of token| API[APIs]
  AG -->|high-risk action| CIBA[CIBA push to user device]
  CIBA -->|approve| API
  AG --> SB[Sandbox: FS, mounts, browser]
  SB --> FUZZ[Fuzz with 1,000 tasks]
  AG --> OUT[Output] --> VETO[Post-generation veto] --> USER[User-facing UX]
```

## Shared themes and disagreements
- **Shared:**
  - The shift from chat to autonomous cloud co-workers.
  - Raw intelligence needs harnesses, sandboxes and permission boundaries.
  - Human approval (CIBA, veto layers, analyst verification) remains vital.
- **Disagreement: replacement.** Finance says humans stay central; protocol speakers envision autonomous agent networks.
- **Disagreement: identity specs.** Rigid specs (static agent cards, "passports") risk a "keycard effect" that throttles adoption; others push auth.md and CIBA.

## Per-video notes
> Gemini merged pairs of videos and left several speakers unnamed. Speakers and dates come from the metadata. Gemini's "o.md" is taken to be auth.md (WorkOS talk title).

### [Identity for AI Agents](https://www.youtube.com/watch?v=VSdV-AdSlis)
- **Speakers:** Patrick Riley & Carlos Galan (Auth0) · **Date:** 2026-01-14
- Agents bring OWASP Top 10-listed threats and new modalities (task runners, agent-to-agent).
- Four pillars: user identity, API calls on behalf, human confirmation, M2M security.
- CIBA for out-of-band approval of risky operations.
- Identity as an accumulated record of trust.
- **Keywords:** Auth0, CIBA, delegated access

### [Stop Writing Tone Instructions. Layer Them.](https://www.youtube.com/watch?v=ij-AU9dpJjc)
- **Speaker:** Isadora Martin-Dye (Isadora & Co) · **Date:** 2026-06-26
- Match inferred (Gemini Video 8, "Voice Training / Bloom").
- Examples alone can't give functional guarantees (a category error).
- Multi-layer validation: human edit feedback plus automated evals.
- Layer four: a cheap post-generation veto, like reviewing an intern's email.
- **Keywords:** tone layers, post-generation veto

### [The UX of AI: Making AI-Powered Apps Your Users Don't Hate](https://www.youtube.com/watch?v=L3RuP_q8Bwc)
- **Speaker:** Kathryn Grayson Nanz (Progress Software) · **Date:** 2026-07-18
- Match inferred (Gemini Video 5, unnamed UX speaker).
- Poor AI features drive frustration and disengagement.
- Five pillars: trust, clarity, control, transparency, meaningful benefit.
- Label AI use; don't frame it as magic.
- Replace blank text boxes with guided flows; UX differentiates.
- **Keywords:** AI UX, transparency, guided flows

### [The Next Trillion Internet Users Still Don't Have an Identity](https://www.youtube.com/watch?v=mBNVKkyfnE0)
- **Speaker:** Adi Singh (AgentMail) · **Date:** 2026-10-12
- Not covered in Gemini's answer (title only).

### [Auth for Agents: Let AI Sign Up for Your Product with auth.md](https://www.youtube.com/watch?v=nSkmXakJ6eo)
- **Speaker:** Michael Grinich (WorkOS) · **Date:** 2026-10-12
- Match inferred (Gemini's "o.md" content in Videos 3–4 and 6–7).
- Signup flows, dashboards and CAPTCHAs are built for humans and block agents.
- Agent-native discoverability and capability declarations.
- A markdown file publishes registration and auth instructions on existing web standards.
- **Keywords:** auth.md, agent signup

### [1,000 Agent Tasks in a Sandbox: What Breaks When LLMs Run Code](https://www.youtube.com/watch?v=k72eLcYpVys)
- **Speaker:** Kevin Orellana (AWS) · **Date:** 2026-10-12
- Overnight agent runs against sandbox hosting expose failure modes (Bedrock AgentCore).
- Cloud browsers hit memory limits more than code interpreters.
- Failures cluster on filesystem permissions and mounts.
- Gemini cites research where exploit agents reach up to 100% on benchmarks.
- Fuzz sandboxes across many domain tasks.
- **Keywords:** sandbox fuzzing, AgentCore

### [Sandboxes Aren't Optional: 4 Ways to Isolate Coding Agents](https://www.youtube.com/watch?v=iH_wV8BbS24)
- **Speaker:** Robert Brennan (OpenHands) · **Date:** 2026-10-12
- Match inferred, low confidence (Gemini Videos 6 & 7, unnamed).
- Shift from copilots to cloud agents running in harnesses.
- The LLM is an engine needing a chassis: sandboxes, filesystems, feedback loops.
- **Keywords:** cloud agents, harness, isolation

### [Why AI Won't Replace Stock Pickers](https://www.youtube.com/watch?v=y2dyD6slKxE)
- **Speakers:** Jack Woodruff (Candlestick) & Vinoo Ganesh (Kepler) · **Date:** 2026-10-30
- Alpha still means finding a divergent view across a mosaic of information.
- Investing is time management; AI compresses prep.
- Senior human verification stays; vendor data security is a CTO priority.
- A no-analyst, all-agent fund is unlikely to beat elite human-in-the-loop funds.
- **Keywords:** alpha, analyst augmentation

## Glossary
| Term | Definition |
|---|---|
| CIBA | Flow where a client starts auth and the user approves on a separate device |
| auth.md | Proposed markdown file telling agents how to register and authenticate |
| Harness engineering | Building the infrastructure that turns an LLM into a safe agent |
| Fuzz testing | Feeding unexpected inputs or many workflows to find failures |
| Post-generation veto | Automated final check before output is released |

## Background and context
- **CIBA:** the OpenID spec defines a flow with "direct Relying Party to OpenID Provider communication without redirects through the user's browser", where the user starts on a Consumption Device but "authenticates and grants consent on the Authentication Device" ([OpenID](https://openid.net/specs/openid-client-initiated-backchannel-authentication-core-1_0.html)).

## References
- Videos linked above (8).
- https://openid.net/specs/openid-client-initiated-backchannel-authentication-core-1_0.html
- Gemini notebook `24250cb8-445d-4144-bd80-df3d77f7e3b2` (Nabat account)
- Index: [[README]]
