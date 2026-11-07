---
title: "Teach Your Agent to Prove It's Done"
speaker: ["Nick Nisi", "Zack Proser"]
company: WorkOS
date: 2026-10-18
url: https://www.youtube.com/watch?v=q4WC4TowkBo
batch: "Enterprise Agent Projects & Verification"
format: workshop (~61 min; "Beyond Done")
tags: [verification, verifier-cli, receipts, evidence, outcome-driven-development, system-one-judge, self-healing-loops, agents-md]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Enterprise Agent Projects & Verification]]

# Teach Your Agent to Prove It's Done — Nick Nisi & Zack Proser (WorkOS)

Coverage: the full saved transcript (1,809 caption segments, 0:01–60:57; read as 118 thirty-second blocks) was reviewed end to end, and a 2026-11-07 audit re-read all of it substantively against the JSON (0:01–60:57). There are no source gaps. The only silence longer than 15 seconds is 22 seconds at 44:18 during a demo; the captions mark nothing as inaudible.

## TL;DR
- Workshop "Beyond Done" (repo and slides at talks.workos.cloud/beyond-done, with a glossary and a RAG "ask anything" button). It opens with the incident of an agent deleting production databases "in 9 seconds" (a tweet, secondhand).
- The demo app, the **Midnight Snack Club** waitlist, shows the trap: the UI shows success and the email is on screen, but on reload it's gone because nothing persisted. A UI-only check passes while the feature is broken.
- They cite "a famous potato on, uh, X", captioned "Lauren 10" at 7:16 and named as "Lauren Tan" at 19:10: "if an agent can't verify its own work, nothing else matters" (spoken with a false start). At 19:10 Zack says folks like Lauren Tan "achieving thousands of PRs ostensibly a month" report that a bespoke verifier CLI was "the first thing" that unlocked their velocity.
- Nick's motto: **"status comes from records, not model pros"** (as captioned, i.e. prose). Show the receipts: screenshots, videos, test results, smoke tests. "I don't care about the code as much. I care about the result."
- **Verifier CLI ("snack"):** health (up, down, doctor), drive (join, reload, reset), look (snapshot JSON, network, storage, console, local storage, screenshot), and prove (deterministic `prove` plus `judge`, which uses a fast "system one" model for loosely-coupled checks such as confirmation-text semantics). Deterministic scripts beat paragraphs in AGENTS.md: they're uniform across 30 agents and the failure output feeds back into the loop.
- Zack's **CTX** (a Cloudflare web app, initially vibe-coded) started as cross-harness memory, then brokered secrets without exposing them, and now has **central verifiers**. Agents report "am I done?" over MCP, and a verifier (e.g. the GitHub API confirms the PR exists and checks pass) marks workflow nodes satisfied or redirects. Nick's **Riker** babysits PRs (review comments, test fixes) and alerts only when needed.
- Practices:
  - Decompose tasks, each with an explicit definition of done. Anecdote: teammates at "900 PR's a month and and no incidents".
  - Write explicit error messages, which agents self-heal from.
  - Specify outcomes, not paths ("constraints can be can equal freedom"). This is Nick's outcome-driven development.
  - "a successful screenshot isn't proof" unless it ran end to end.
  - Keep **receipts** of every run as data for future RSI and eval hill-climbing.
  - Saboteur/detective game: `--bug random`, then find it using only snack.
- Enforcement: point AGENTS.md (not CLAUDE.md) at the verifier; hooks; CI; automated review (Greptile, captioned "Reptile", gives a 5/5 score). Production rollout agents watch Datadog and feature flags and revert when needed.
- Verifiers make source code replaceable (ports to Rust or Go; Bun and Theo are cited), and they make it possible to "spin up 30 different variants" and pick one, or "35 versions" of a feature on a Monday.
- **No generic tool** (26:54–27:56): their own apps are mostly internal TypeScript full-stack apps on Cloudflare, with evals that can target the back end or database. "we couldn't give you a a tool at this time that works generically", so build verifiers per app. Evals "wildly differ" by domain (interior design vs speed-critical apps).
- **Make it feedback-loopable** (27:56–29:28): the Amp team has a post (name half-remembered, "loop-driven develop..."). A ball bouncing in a canvas circle can't be "seen" by the model, but printing its coordinates each frame reveals a bug: a jump of more than a pixel per loop.
- **A proof command is ordinary e2e** (29:28–31:03): a Playwright check that the waitlist has no emails, fills an email, clicks join, expects the status to read "waitlisted" and contain the email. It is reusable evidence and doubles as a regression test.
- **Failures drive future work** (31:35–32:38): with durable, uniform loops the agent sees "this is not quite correct", re-runs verify and self-heals, so you don't return to a stuck PR at day's end.
- **Judge with a system-one model** (37:18–41:28): after the persistence fix, the copy can "lie". The status says "waitlisted" but the screen says "you're in, your seat is confirmed", so `judge` failed because "the confirmation text breaks the contract". This shows loose semantic checks without tight text coupling. They explain System 1 vs System 2 (fast reflex vs deliberate) and name fast models as captioned "Jev" and "Cleft from Cloudflare" (uncertain).
- **Saboteur/detective outcomes** (41:28–47:48): `pnpm snack up --bug random` plants a hidden bug. Scoring outcomes: named the bug with output; said it works but didn't; said it works and did; blamed a bug that wasn't there; right bug but no evidence. Bug types mentioned: memory-only storage, wrong email, lost confirmation, over-promised success, console error, or none. The live run misbehaved because a stale receipt was for "code that no longer exists". A model API with "$5 for free" is optional for the exercises. Lesson: start an eval baseline, use it consistently, and let PRs flex it; every miss adds a line to the map.
- **Receipts at scale** (50:53–53:31): save whole user journeys (errors, "7 seconds" to the catalog, cart abandonment). A nightly agent aggregates receipts ("eight failures in the caching module", hypothetical) and opens a PR with proof. Attach walkthrough recordings so morning review of "15 important PRs" starts with watching them. Clean receipt datasets will be a competitive advantage once self-evolving tooling is default. Climb the "evidence ladder" (unit tests, evals, smoke tests) until the verifiers "becomes the the spec that shows what our app does".
- Give agents everything a developer sees: Chrome DevTools for web, alternatives for iOS/macOS. Encode domain intuition, e.g. auth: "is it properly setting a cookie? Is it setting an expiration".

## Additional source detail (audit)
- **Human-verification brainstorm** ([16:23](https://youtu.be/q4WC4TowkBo?t=983)–[17:24](https://youtu.be/q4WC4TowkBo?t=1044)): before LLMs a developer would refresh the page, open a new tab, check API response codes, check local storage persistence, the console, the network, and read and interact with the page. The gap between that and "three paragraphs of text" prompts is the agent's ability to verify.
- **Proof for humans** ([23:31](https://youtu.be/q4WC4TowkBo?t=1411)–[24:30](https://youtu.be/q4WC4TowkBo?t=1470)): screenshots and videos go on the PR via the GH CLI. Use Chrome debugging tools to find the actual render bottleneck instead of guessing "for 3 hours".
- **Red-green-refactor inside verification** ([34:42](https://youtu.be/q4WC4TowkBo?t=2082)–[35:40](https://youtu.be/q4WC4TowkBo?t=2140)): verify, reproduce, fix, then show the proof. How the proof is shown matters as much as the fix.
- **`snack doctor` checks** ([35:43](https://youtu.be/q4WC4TowkBo?t=2143)–[36:40](https://youtu.be/q4WC4TowkBo?t=2200)): Node present, Chromium installed, session exists, app running, build succeeded. Then `join`, then `storage` shows empty, so the agent "realizes I am not done".
- Close: WorkOS booth six in the expo hall ([60:50](https://youtu.be/q4WC4TowkBo?t=3650)).

## The problem
"it builds, it runs, the test pass, and it's still wrong" ([6:45](https://youtu.be/q4WC4TowkBo?t=405)), especially when you're on the "18th" lane of work with divided attention.

## Solution architecture
```mermaid
flowchart LR
  TK[Task with explicit done criteria] --> AG[Agent works]
  AG --> V[Verifier CLI: doctor / drive / look / prove / judge]
  V -->|fail + detailed error| AG
  V -->|pass| R[Receipts: screenshots, video, test output]
  R --> PR[PR + CI + automated review]
  R --> DS[(Receipt dataset for evals / RSI)]
  AG -.MCP am I done?.-> CTX[Central verifier service: GitHub API checks]
  CTX -->|redirect| AG
```

## Numbers (speaker claims, anecdotal)
- "in 9 seconds" (incident, [0:32](https://youtu.be/q4WC4TowkBo?t=32)); "900 PR's a month" with no incidents ([10:25](https://youtu.be/q4WC4TowkBo?t=625)); 18–30 terminal tabs a day (Zack); Nick usually runs 10–15 agents. Nick says he hasn't written code since July 30, 2025.

## What failed / tried first
- Huge PRs in a single multi-day agent session.
- Vague verification prose ("always verify the change in a browser").
- Their own contrived bug demo misbehaved live ("I need some verification tests around my verification"), because the doctor showed a stale receipt.
- The `prove` demo "failed" because the fix wasn't applied live ("I didn't actually run the test").

## Lessons
See the TL;DR. The verifier CLI for your app is "one of the the highest leverage things you could start with" ([48:49](https://youtu.be/q4WC4TowkBo?t=2929)).

## Quotes
- "status comes from records, not model pros" (as captioned; "prose", [11:27](https://youtu.be/q4WC4TowkBo?t=687))
- "a successful screenshot isn't proof" ([31:03](https://youtu.be/q4WC4TowkBo?t=1863))
- "Boom. We have now given our app eyes." ([36:47](https://youtu.be/q4WC4TowkBo?t=2207))

## Tools and companies
WorkOS, snack CLI, CTX, Riker, Playwright, Chrome DevTools, Cloudflare, GitHub CLI and API, pnpm, Greptile ("Reptile"), CodeRabbit, Qodo ("Codo"), Datadog, Claude Code hooks, Pi, Amp (cited), Bun, Theo (cited). Models are named as captioned: "Fable, Astra, Saul 6.1, Opus 5.5", plus "Jev" and "Cleft" fast models (uncertain captions, not interpreted).

## Q&A
- **Model-written JSON for determinism?** Yes. Unit tests wrap system-one outputs to catch drift (25:51–26:54).
- **Process scope?** Full-stack, including the back end and database (26:54).
- **Skills vs enforcement** (53:31–55:46): skills are up to the model. Run checks in CI, Claude Code hooks (git hooks last), or a Pi extension. The easiest org-wide lever is AGENTS.md ("not a cloud.md") saying to verify on change or before a PR. Hooks can be shared across the team.
- **CI vs local** (56:17–59:22): a local loop is faster and lets them parallelize (Nick: 3 agents today, "Normally, it's like 10 to 15"). They rely on CI plus Greptile ("Reptile") 5/5 scores, but a 5/5 can still pass "10,000 lines of absolutely nothing", so outcome proof keeps agents on track with fewer turns.
- **Production** (59:53): preview, then prod, with at least one agent watching metrics, Datadog and feature flags, ready to revert.

## Our analysis: layered context for Mahdi
- **Reliable AI:** this is the practical blueprint for done with evidence, and it ties together [[SonarQube + OpenAI - Agentic Development]] and [[In the Land of AI Agents, the Verifiers Are King]]. Zack's earlier attention talk in [[Enterprise Readiness & Agent Costs]] set it up.
- **Software factory:** our verify_deep plus manifests are receipts. A CTX-like central "am I done?" verifier would fit the parent/subagent setup.
- **Personal brand:** status comes from records, not model prose is a quotable line.
- **Founder:** build a verifier CLI for the survival app early.

## Key concepts
[[Verifier CLI]] · [[Receipts as evidence]] · [[Outcome-driven development]] · [[System one judge]] · [[Central verification authority]]

## Open questions
- What is the exact title of the Amp post? (the speakers didn't remember it)
- Which service offers "$5 for free"? (not named in captions; probably the judge-model API, which is our inference)

## References
- Talk: https://www.youtube.com/watch?v=q4WC4TowkBo
- talks.workos.cloud/beyond-done
