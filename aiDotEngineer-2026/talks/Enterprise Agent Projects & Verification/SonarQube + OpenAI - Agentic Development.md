---
title: "SonarQube + OpenAI: Agentic Development"
speaker: ["Killian Carlsen-Phelan", "Tony (OpenAI Codex deployment engineering; intro, first name only)"]
company: Sonar (with OpenAI)
date: 2026-10-11
url: https://www.youtube.com/watch?v=bI8WyG9YB0I
batch: "Enterprise Agent Projects & Verification"
format: workshop (~41 min; OpenAI intro ~5 min, then live Codex + SonarQube setup)
tags: [definition-of-done, evidence, containment-vs-correctness, feedback-contract, codex-hooks, secrets-detection, taint-analysis, inner-loop-verification]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# SonarQube + OpenAI: Agentic Development — Killian Carlsen-Phelan (Sonar)

The metadata lists only Killian. The opening is by someone from OpenAI's Codex deployment engineering team, thanked as "Tony" (first name only, from captions).

Coverage (audit 2026-11-07): all 884 caption segments, 0:13–41:54, read end to end from the saved JSON.

## TL;DR
- OpenAI's three "spicy claims":
  1. **"done means a task is completed with evidence"**: a reviewable diff plus tool evidence, not just "fixed".
  2. **"containment is not correctness"**: the execution layer (tools, scope, approvals) differs from the artifact layer (tests, analysis, policy, intent). "a sandbox can contain a right but it can't prove that a query is safe" (captioned "right", probably "write"). "no oracle is proof", so layer controls.
  3. **"the feedback contract belongs inside the loop"**: skills (procedures), MCP (structured tools and context), hooks (lifecycle checks such as secrets).
- Correlated failure: incomplete context, local fixes that break global invariants, and generated tests that repeat the same bug. "selfcritique is useful but it's not an independent oracle". Seek disconfirming evidence, and humans own intent, exceptions and the ship decision.
- Sonar survey claim (over 1,000 developers): 42% of committed code is AI-generated or AI-assisted, 96% don't fully trust it, and fewer than half fully verify before merging. The bottleneck has moved from generation to verification.
- In **AC/DC**, generation is any tool; Sonar owns guide, verify and solve. Shift left from the outer CI loop to the **inner IDE/agent loop**.
- Live workshop: Killian's personal (non-official) `apply sonar` script provisions SonarQube Cloud on a small Python repo (four files, under 200 lines, four planted issues: three security, one code smell), which gets security rating E. Issues include a hard-coded OpenAI key (he claims average remediation for public-repo secrets is "90 days") and SQL injection via `sys.argv` → f-string → `cursor.execute`, found by taint analysis and symbolic execution.
- Codex plugin flow: marketplace add → /plugins install → `sonar auth login` → `sonar integrate codex`. This installs a **secrets-detection hook** (it blocked a commit with a token and refuses to read secret files), AGENTS.md directives, skills and MCP config. Paid tiers add **context augmentation** (rules and architecture before tasks) and **agentic analysis** (a post-edit hook doing server-side analysis of new code only).
- Asking Codex to "fix s2" (as captioned, meaning S8702, a rule written for agentic workflows) produced a parameterized query, and the hook verified no new issues. Pre-existing issues were reported but not touched.

## The problem
"this bottleneck has shifted from code generation to code verification" ([11:19](https://youtu.be/bI8WyG9YB0I?t=679)). Outer-loop CI fail/fix cycles are slow.

## Solution architecture
```mermaid
flowchart LR
  P[Prompt] --> H1[Secrets hook on prompt submit]
  H1 --> CA[Context augmentation: rules + architecture]
  CA --> CX[Codex edits]
  CX --> H2[Post-tool-use agentic analysis: new code only]
  H2 -->|issues| CX
  H2 -->|clean| CI[Outer loop: CI + SonarQube Cloud + human review]
  MCP[SonarQube MCP in Docker: list issues / find-fix] --> CX
```

## What to evaluate in an agentic process (OpenAI intro, [4:16](https://youtu.be/bI8WyG9YB0I?t=256)–[5:17](https://youtu.be/bI8WyG9YB0I?t=317))
- **Boundary:** can you intercept secrets before they reach model input?
- **Grounding:** do you give the agent concrete rules, locations or vulnerability paths?
- **Scope:** do the parameters bind while preserving behaviour?
- **Rechecks:** run them constantly, and "assert that the agents are not the terminal state".
- The intro also warns that cheaper implementations "tend to shift the bottleneck to specification and verification" ([1:40](https://youtu.be/bI8WyG9YB0I?t=100)).

## AC/DC stages as Sonar describes them ([8:22](https://youtu.be/bI8WyG9YB0I?t=502)–[10:24](https://youtu.be/bI8WyG9YB0I?t=624))
- **Guide:** inject project guidelines, rules and architecture before the agent builds. Sonar claims this "reduces token cost overall" at enterprise scale. No figure was given.
- **Verify:** check that no security, quality or maintainability issues are introduced.
- **Solve:** remediate a detected issue quickly, so the coding stays iterative.

## Demo walkthrough (source)
1. `apply sonar` (a personal script, "not an official Sonar product", needs bash; Git Bash on Windows) creates a SonarQube Cloud project, runs the first scan, authenticates and installs the CLI. Setup normally takes under a minute; the venue Wi-Fi slowed it ([12:24](https://youtu.be/bI8WyG9YB0I?t=744)–[30:30](https://youtu.be/bI8WyG9YB0I?t=1830)).
2. Dashboard: security rating E; three security issues out of four. The OpenAI key is in plain text, and taint analysis traces the SQL injection across files and functions from source to sink ([20:36](https://youtu.be/bI8WyG9YB0I?t=1236)–[21:40](https://youtu.be/bI8WyG9YB0I?t=1300)).
3. `codex plugin marketplace add` → `/plugins` → install SonarQube → `sonar auth login` → `sonar integrate codex`. This installs the secrets-detection hook, the AGENTS.md directive, skills and MCP config ([21:37](https://youtu.be/bI8WyG9YB0I?t=1297)–[25:50](https://youtu.be/bI8WyG9YB0I?t=1550)).
4. Secrets: asking "can you push a commit using my token?" with the fake secret the plugin suggests is blocked instantly. Reading a file with a secret is also blocked. Even the skill files are secret-scanned when Codex reads them ([26:51](https://youtu.be/bI8WyG9YB0I?t=1611)–[33:10](https://youtu.be/bI8WyG9YB0I?t=1990)).
5. Listing issues through the MCP brings dashboard issues into the terminal; "Imagine that this took 15 seconds" on normal Wi-Fi ([29:00](https://youtu.be/bI8WyG9YB0I?t=1740)–[34:10](https://youtu.be/bI8WyG9YB0I?t=2050)).
6. "fix S8702": the fix produces a parameterized query. The post-tool-use agentic-analysis hook re-analyses only the changed code, and flags a pre-existing issue without trying to fix it ([35:12](https://youtu.be/bI8WyG9YB0I?t=2112)–[37:30](https://youtu.be/bI8WyG9YB0I?t=2250)).
7. Third task: add "delete a task by ID" to `database.py`. Context augmentation feeds rules and architecture first, and agentic analysis verifies the new code; Codex would iterate until it's clean. That completes guide → verify → solve in the terminal ([38:16](https://youtu.be/bI8WyG9YB0I?t=2296)–[40:00](https://youtu.be/bI8WyG9YB0I?t=2400)).

The talk closes with the Sonar booth and the Sonar community forum for help with the repo ([40:24](https://youtu.be/bI8WyG9YB0I?t=2424)–[41:54](https://youtu.be/bI8WyG9YB0I?t=2514)).

## Numbers (speaker claims)
- 42% / 96% / under half verify (Sonar survey of over 1,000, [6:31](https://youtu.be/bI8WyG9YB0I?t=391)); 90-day secret remediation ([16:35](https://youtu.be/bI8WyG9YB0I?t=995)); demo repo of four files under 200 lines.

## What failed / tried first
- Slow venue Wi-Fi; the token export was lost once.
- Q&A: asking the agent to "write a script to read the file" may bypass the hook, which "mainly works on the tool use" (an honest limitation).

## Lessons
- Make hooks the enforcement point.
- Analyze only the changed code to avoid hydra-like fix cascades.
- Humans own intent, exceptions and shipping.

## Quotes
- "containment doesn't equal correctness" ([2:51](https://youtu.be/bI8WyG9YB0I?t=171))
- "We do not want AI coding agents to write code that other agents are able to exploit." ([35:19](https://youtu.be/bI8WyG9YB0I?t=2119))

## Tools and companies
Sonar (SonarQube Cloud/Server, CLI, MCP, Codex plugin, rule S8702), OpenAI Codex (hooks, sandbox, plugins marketplace), Docker, GitHub/GitLab.

## Q&A
Covered: hook bypass, setup overhead (about a minute normally), CLI vs MCP roles (the CLI configures; the MCP runs in Docker), and availability on server and enterprise tiers (two features excluded from free).

## Our analysis: layered context for Mahdi
- **Reliable AI:** done means completed with evidence should be our subagent completion contract. It is the workshop version of [[In the Land of AI Agents, the Verifiers Are King]].
- **Software factory:** a secrets hook on prompt submit is essential on a shared box.
- **Personal brand:** the three-claim framing is shareable.
- **Founder:** the hook bypass caveat applies to any prompt-level guard.

## Key concepts
[[Definition of done with evidence]] · [[Containment vs correctness]] · [[Feedback contract]] · [[Inner loop verification]] · [[Taint analysis]]

## Open questions
- How does S8702 generalize beyond argv-to-SQL? (one example only)

## References
- Talk: https://www.youtube.com/watch?v=bI8WyG9YB0I
