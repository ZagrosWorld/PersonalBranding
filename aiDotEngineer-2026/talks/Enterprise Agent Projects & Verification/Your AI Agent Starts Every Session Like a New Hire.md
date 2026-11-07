---
title: "Your AI Agent Starts Every Session Like a New Hire"
speaker: ["Killian Carlsen-Phelan"]
company: Sonar
date: 2026-10-30
url: https://www.youtube.com/watch?v=8vDzncmzxyg
batch: "Enterprise Agent Projects & Verification"
format: talk + recorded terminal demo (~17 min)
tags: [sonar-vortex, context-navigation, coding-guidelines, deterministic-verification, in-loop-checks, secrets-detection, temp-file-permissions]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# Your AI Agent Starts Every Session Like a New Hire — Killian Carlsen-Phelan (Sonar)

Coverage (audit 2026-11-07): all 466 caption segments, 0:01–17:38, read end to end from the saved JSON. There is no Q&A in the recording; he takes questions at the back of the room.

## TL;DR
- Each agent session is "like a new hired employee". It doesn't know your conventions, guidelines or architecture rules, so it greps around (time, tokens, "a roll of the dice") and replicates existing issues.
- **Sonar Vortex** is a plugin for any coding agent (Claude Code, Codex, Antigravity, or custom agents via configurable MCP clients), built on Sonar's CLI and MCP.
  - **Guide:** before writing, it pulls coding guidelines (default per language plus custom) and a code map (context navigation: where a class lives, parent/child architecture, existing patterns), reusing what the CI SonarQube scan already learned.
  - **Verify:** a quick check on every edit, and a deeper cross-file data-flow check before the agent ends its turn.
- Deterministic, not "another AI checking AI": self-review is "one of the least reliable ways", and agents "think orthogonally" on creation vs review. AI review (Gitar, captioned "Guitar") can sit on top.
- Recorded demo (Claude Code, Java): unzip a GC log into a reused temp file and write a test. Vortex found six findings, two on new lines and four pre-existing (surfaced but not forced). The security finding was a temp file in a shared directory without explicit permissions. Claude's first fix relied on a Java default (owner-only on Mac and Linux), and **Vortex re-ran and said the finding persists** because the rule requires *explicit* permissions. The second fix passed.
- Claims: 36% fewer tokens on average (especially refactoring), 44% fewer production outages, a "very low false positive rate". Survey: over 1,100 developers, 96% don't fully trust AI code, 48% fully verify before pushing.

## The problem
Issues caught at the PR mean "you're already behind" ([4:08](https://youtu.be/8vDzncmzxyg?t=248)). Temp-file permission bugs are "hard to write tests for".

## Solution architecture
```mermaid
flowchart LR
  T[Task] --> G[Vortex guide: guidelines + context navigation map from CI scan]
  G --> E[Agent edits]
  E --> Q[Quick check per edit]
  Q -->|finding on new code| E
  E --> D[Deep cross-file data-flow check before end of turn]
  D -->|persists| E
  D -->|clean| PR[PR + optional AI review]
  S[Secrets detection hook] -.-> E
```

## Additional source detail (audit)
- The animation ([4:05](https://youtu.be/8vDzncmzxyg?t=245)–[6:06](https://youtu.be/8vDzncmzxyg?t=366)): the agent is a ball on a grid of files and a token bar at the bottom. Without Vortex it wanders file by file, burning tokens, and finds out at the PR. With Vortex it gets guidelines (architecture, approved libraries, coding standards, all user-set) and a code map, and goes straight to the right files.
- In the recorded session, SonarQube starts automatically: CLI and hook system detected, secrets detection on. The plugin prevents secret leaks "into GitHub and into agent uh context memories", with no Sonar instructions pasted into the prompt ([9:08](https://youtu.be/8vDzncmzxyg?t=548)–[10:00](https://youtu.be/8vDzncmzxyg?t=600)).
- The agent asked Sonar "where does this class live?" and for the project's Java guidelines before writing (context navigation returned parent and child architecture and existing patterns). Without Vortex the same feature "takes longer" because the agent greps around. No figure was given ([10:09](https://youtu.be/8vDzncmzxyg?t=609)–[11:40](https://youtu.be/8vDzncmzxyg?t=700)).
- For automated "factory" workflows he calls the deterministic check "a layer of trust you need to add". He defines deterministic as "every time you run the analysis on the code, you get the same result back" ([12:13](https://youtu.be/8vDzncmzxyg?t=733)–[13:30](https://youtu.be/8vDzncmzxyg?t=810)).
- Claimed benefits: less back-and-forth review, fixes in the moment, more secure code, less remediation spend ([16:20](https://youtu.be/8vDzncmzxyg?t=980)–[17:20](https://youtu.be/8vDzncmzxyg?t=1040)).

## Numbers (speaker claims, vendor)
- 36% fewer tokens; 44% fewer outages ([7:16](https://youtu.be/8vDzncmzxyg?t=436)); 1,100+ survey, 96% / 48% ([3:37](https://youtu.be/8vDzncmzxyg?t=217)); the feature took "under 2 minutes"; Sonar "almost two decades" old. The survey size differs from the workshop talk's over a thousand, which is consistent.

## What failed / tried first
- Agent-written tests didn't catch the permissions issue.
- The first fix leaned on a platform default.
- Grep-based context discovery wastes tokens.

## Lessons
"outside of model choice, the context and steering from the get-go that agents receive is the single greatest lever" ([10:55](https://youtu.be/8vDzncmzxyg?t=655)). Enforce on new code and only surface old issues.

## Quotes
- "this is not another AI checking AI" ([12:59](https://youtu.be/8vDzncmzxyg?t=779))
- "The finding persists because the temp file is still in a shared directory." (agent and tool output, [15:05](https://youtu.be/8vDzncmzxyg?t=905))

## Tools and companies
Sonar (SonarQube, Vortex, CLI, MCP, secrets detection, Gitar AI review), Claude Code, Codex, Antigravity, GitHub.

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Reliable AI:** a deterministic re-check catching a looks-fixed fix is the strongest argument in this batch. It pairs with [[SonarQube + OpenAI - Agentic Development]].
- **Software factory:** front-loading guidelines and a code map is our AGENTS.md plus repo map.
- **Personal brand:** the new-hire metaphor is relatable.
- **Founder:** pick explicit, high-bar rules over platform defaults.

## Key concepts
[[Agent onboarding context]] · [[Deterministic verification]] · [[Context navigation]] · [[New-code-only enforcement]]

## Open questions
- What is Vortex's false-positive rate in numbers? ("very low", unquantified)

## References
- Talk: https://www.youtube.com/watch?v=8vDzncmzxyg
