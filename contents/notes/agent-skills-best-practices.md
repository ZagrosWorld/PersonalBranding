---
title: "Note: Agent skills best practices"
source: "[[sources/agent-skills-best-practices]]"
video: https://www.youtube.com/watch?v=qYNs80FKIVc
channel: IBM Technology
category: "[[book/chapters/04-agent-skills]]"
pillars: [evals-and-reliability, demo-vs-production]
tags: [agent-skills, skill-md, progressive-disclosure, deterministic-scripts, supply-chain-security]
---

# Five rules for agent skills: trigger, expertise, lean, scripts, vetting

#agentskills #skillmd #progressivedisclosure #deterministicscripts #supplychainsecurity

**Chapter:** [[book/chapters/04-agent-skills]] · **Pillars:** evals and reliability, demo vs production
**Related:** [[notes/skills-vs-mcp-vs-rag-vs-memory]] · [[notes/four-types-of-agent-memory]] · [[notes/secure-agents]] · [[notes/mattpocock-skills-workflow]] · [[research/agent-skills-best-practices]] · [[posts/agent-skills-best-practices]]

## Summary
A skill is procedural knowledge in a folder: a SKILL.md file plus optional references and scripts. Two IBM presenters give five practices. 1) The description is the trigger: say what the skill does and when to use it, and lean a little pushy because models under-trigger. 2) Build from real expertise, by doing the task once by hand or from old reports and runbooks; the most valuable section is gotchas. 3) Spend context wisely: only write what the model doesn't know, keep the body under about 500 lines, move the rest to references/. 4) Use deterministic scripts for fragile steps; their compliance report's totals stopped breaking once the math became a script. 5) Vet third-party skills like any dependency.

## Key ideas
- **Description is the trigger:** only name + description load at startup. Say what and when. Slightly pushy beats vague.
- **Real expertise, not LLM mush:** walk the task by hand, or mine runbooks, reports and PR feedback.
- **Gotchas are the highest-value section:** every manual correction is a gotcha to write down.
- **Lean body:** under ~500 lines / ~5,000 tokens; split into references/ (progressive disclosure).
- **Match prescriptiveness to fragility:** loose step → instructions; fragile step → code in scripts/. Say 'run this' vs 'read this'.
- **'You can't test your way to trust':** for parts that must be right, take the guess out of the loop.
- **Vet before running:** a skill can run code with access to files and API keys.

## Diagrams
```mermaid
flowchart TB
  subgraph skill-folder
    S[SKILL.md: name + description + body]
    R[references/: loaded on demand]
    X[scripts/: run, not read]
  end
  St[Startup: name + description only] --> S
  S -->|needs detail| R
  S -->|fragile step| X
```

## Notable quotes
- "The description is the trigger" [▶ 1:27](https://www.youtube.com/watch?v=qYNs80FKIVc&t=87s)
- "very generic mush" [▶ 3:56](https://www.youtube.com/watch?v=qYNs80FKIVc&t=236s)
- "the highest value section you can put in the skill body is gotchas" [▶ 5:08](https://www.youtube.com/watch?v=qYNs80FKIVc&t=308s)
- "Match how prescriptive you are to how fragile the step is" [▶ 8:24](https://www.youtube.com/watch?v=qYNs80FKIVc&t=504s)
- "take the guess out of the loop" [▶ 10:05](https://www.youtube.com/watch?v=qYNs80FKIVc&t=605s)

## Mahdi's angle (needs [FILL])
- Which correction do you make to your agent every week that should be a gotcha? [FILL]
- Which step in your workflow is too fragile for the model to improvise? [FILL]

Source: [[sources/agent-skills-best-practices]] · Back to [[book/outline]]
