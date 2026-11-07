---
title: "Stop Telling Agents How"
speaker: [Dan (OpenProse creator), Raymond, Jose]
company: OpenProse
date: 2026-10-18
url: https://www.youtube.com/watch?v=7T-gldvgfpo
batch: "Agent Context Limits & Speed"
format: talk + live demo + Q&A (~49 min)
tags: [declarative-prompting, contracts, openprose, event-driven-agents, composition, adversarial-review, meta-harness, quant-model-documentation]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Stop Telling Agents How — OpenProse (Dan, Raymond, Jose)

Speakers' surnames are not given in the transcript.

Coverage (audit 2026-11-07): all 1,406 caption segments, 0:01–49:28, talk, two demos and Q&A, read end to end from the saved JSON. Roles from the talk: Dan is the creator of OpenProse (12 years in software); Raymond is a PhD and two-time founder who built run.prose.md; Jose was early at Google Cloud.

## TL;DR
- The constant across model and harness generations is communicating intent. The skill has moved from prompting → context engineering → harness engineering → **contract composition**.
- **Declare the what, not the how**: the outcome, goal or end state, written as a markdown **contract**. Composition over inheritance. Telling the agent how leaves "cost and and intelligence on the table" ([4:45](https://youtu.be/7T-gldvgfpo?t=285)).
- OpenProse is "just markdown", even its compiler and VM ("You are the compiler. This is not an analogy."). It is **event-driven, not chat**: a job is a contract plus a trigger (cron or webhook).
- It is a meta-harness: "bring your own harness" (Claude Code, Codex, your own). The only real requirement is sub-agents.
- **Pinning the how:** start loose with an expensive model, then shrink-wrap a golden trace into procedural steps to cut cost.
- Use cases: adversarial PR review on every pull request (some PRs went through 14 review rounds) and quant-model regulatory documentation for banks.

## The problem
Smart agents still need intent extracted from your head. Self-review is biased: "you don't want the same model checking the thing that was done" ([24:34](https://youtu.be/7T-gldvgfpo?t=1474)). Chat is the wrong interface for repeatable work. Chat-tuned agents "are not necessarily like the best type of AI for workflows that don't have human conversation" ([40:38](https://youtu.be/7T-gldvgfpo?t=2438)).

## Solution architecture
```mermaid
flowchart LR
  TRG[Trigger<br/>cron / webhook: GitHub PR, issue, Slack] --> JOB
  subgraph JOB[Job = contract + trigger]
    K[Kernel markdown<br/>bootloader, index, best practices] --> HAR[Your harness<br/>Claude Code / Codex / own]
    C[Prose program = contract<br/>goal, inputs, outputs,<br/>sub-agents, skills, tools] --> HAR
    HAR --> SUB[Sub-agents<br/>fan-out, loops, adversarial review]
    SUB --> V[Fresh-session check<br/>vs contract]
    V -->|not met| SUB
  end
  V -->|met| OUT[Commit / review / document]
  DEP[Missing skill or tool dependency] -.->|do not compile| C
```
- If declared dependencies such as the Exa skill or CLI are missing, "just don't run the program" ([10:29](https://youtu.be/7T-gldvgfpo?t=629)).
- Spend gates: anything that costs money needs a human confirm click ([21:29](https://youtu.be/7T-gldvgfpo?t=1289)).
- A DAG of intermediate contracts works as checkpoints, so you can shape the how without writing procedures ([45:21](https://youtu.be/7T-gldvgfpo?t=2721)).
- Planned: cheap decision or classifier models as end-of-job verifiers, an event router and a semantic memoizer for upstream changes. They call these "Jeff"/"Jev" in the captions; the exact name is unclear.

## Additional source detail (audit)
- **Three audiences** ([6:07](https://youtu.be/7T-gldvgfpo?t=367)–[9:20](https://youtu.be/7T-gldvgfpo?t=560)): regulated industries need no procurement or IT, since only markdown files are deployed onto their existing agents, inference and guardrails. Non-coders: "if you can read logical English, you can read Open Prose", and the agent writes the program. Developers: the compiler and VM are themselves prompts.
- **Hosted app demo** ([19:20](https://youtu.be/7T-gldvgfpo?t=1160)–[30:30](https://youtu.be/7T-gldvgfpo?t=1830)): a program in edit mode is markdown whose H3 headers carry types. The front matter holds the cloud configuration, so a program exported as pure markdown uploads identically elsewhere. A voice agent was asked to write a PR-review program "as if you are a a grumpy senior developer who doesn't like AI-generated code". The spend gate required a confirm click, then deployment as the "Grumpy AI skeptic PR review" job. Manual path, in the jobs tab: schedule (cron), an open-ended webhook, or the GitHub PR trigger, with a choice of the top three OpenAI models.
- **Dogfooding** ([22:30](https://youtu.be/7T-gldvgfpo?t=1350)–[24:30](https://youtu.be/7T-gldvgfpo?t=1470)): they built the GitHub-webhooks feature with OpenProse itself. Staging and prod give different reviews, and the developer agents can't consider a job complete until they address the review feedback.
- **Quant-docs demo** ([32:57](https://youtu.be/7T-gldvgfpo?t=1977)–[37:00](https://youtu.be/7T-gldvgfpo?t=2220)): in Codex, "boot the kernel" then `prose run <program>`. Only two inputs: the public kernel and the program (regulatory requirements as a contract). Run on a cheap model for speed against the public SOFR curve, so no bank data was shown.
- **Best practices** ([38:18](https://youtu.be/7T-gldvgfpo?t=2298)–[41:10](https://youtu.be/7T-gldvgfpo?t=2470)): the kernel ships best practices and anti-patterns for declaring outcomes. Raymond's DSPy joke: "Oh, no, I have to know what I want now". OpenProse is looser than DSPy signatures.
- **Composition patterns** ([41:10](https://youtu.be/7T-gldvgfpo?t=2470)–[45:00](https://youtu.be/7T-gldvgfpo?t=2700)): multiple contracts can be injected into one run. Upstream changes trickle down like React-style memoization. The article example: researcher, writer (fed the last 10 good articles) and copy-editor sub-agents in "100 lines of markdown", which "might take them 10 hours". It can express all six dynamic-workflow shapes (fan-out/fan-in, adversarial review, loop until a condition is met, and so on).
- **Requirements** ([45:49](https://youtu.be/7T-gldvgfpo?t=2749)–[46:40](https://youtu.be/7T-gldvgfpo?t=2800)): sub-agents are "pretty much the only one". Bash isn't strictly needed, since they can run in VM isolates in code mode.
- **Economics** ([28:20](https://youtu.be/7T-gldvgfpo?t=1700)–[29:00](https://youtu.be/7T-gldvgfpo?t=1740)): with a hosted model, the roughly 100,000-token kernel prefix can be cached.
- **Who uses it** ([48:49](https://youtu.be/7T-gldvgfpo?t=2929)–[49:20](https://youtu.be/7T-gldvgfpo?t=2960)): more users do ops, product management and quant documentation than software engineering.

## Numbers (speaker claims)
- The full kernel or system prompt is "close to 70,000 tokens, 80,000 tokens" ([17:44](https://youtu.be/7T-gldvgfpo?t=1064)).
- PR backpressure: "dozens and dozens" of PRs in a few days, some with "14 rounds of review" ([23:31](https://youtu.be/7T-gldvgfpo?t=1411)).
- A big bank has "4,000 or so models" re-documented yearly, a problem worth "10 to 50 million dollars a year" ([37:01](https://youtu.be/7T-gldvgfpo?t=2221)). They call the quality "shockingly good", judged by quant ratings and historical benchmarks; no figures were given.
- Dan was named "the best prompter" in the EleutherAI Discord in April 2021; that skill lasted "two or three years" ([0:32](https://youtu.be/7T-gldvgfpo?t=32)).

## What failed / tried first
- An earlier human-readable kernel format drew complaints. It's now formatted for agents only ([34:57](https://youtu.be/7T-gldvgfpo?t=2097)).
- Agent-decided state-change detection for downstream dependencies was "very expensive to run" ([42:44](https://youtu.be/7T-gldvgfpo?t=2564)).
- Weakness they admit: the agent itself says "I have met the contract", and results vary across models ([27:10](https://youtu.be/7T-gldvgfpo?t=1630)).

## Lessons
- Use contracts for work that is frequent, reliable, repeatable and auditable. Use chat for one-offs and exploration ([41:10](https://youtu.be/7T-gldvgfpo?t=2470)).
- Verify in a fresh session against the contract, not with the same model.
- Keep SOPs in-house: run on open models with your own harness so institutional knowledge doesn't go to the labs ([32:21](https://youtu.be/7T-gldvgfpo?t=1941)).
- Versioned text contracts are a natural RL substrate later.
- Compared with DSPy: similar intent, opposite implementation. DSPy isolates LLM calls behind typed code; OpenProse lets "everything be in fuzzy land".

## Quotes
- "We want to tell it what what to do, not how to do it" ([4:45](https://youtu.be/7T-gldvgfpo?t=285))
- "it's just markdown" ([5:49](https://youtu.be/7T-gldvgfpo?t=349))
- "a job is a contract plus a trigger" ([12:04](https://youtu.be/7T-gldvgfpo?t=724))
- "We want to be this uh thing that is compiled by the harness." ([18:47](https://youtu.be/7T-gldvgfpo?t=1127))

## Tools and companies
OpenProse ("Open Pros" in captions; run.prose.md, `npx skills add` the OpenProse skill), Claude Code, Codex, OpenAI models, Exa, GitHub webhooks, Slack, DSPy, the Anthropic dynamic-workflows post, Matt Pocock's workflow ("auto Pocock"), the SOFR curve ("sofa curve" in the caption) as a demo model.

## Q&A
Most of it is covered above: pinning the how, contract composition and the dependency DAG, decision models as verifiers, RL on text, and spec-driven development (contracts compose with spec workflows). Kernel shrinking uses "an evolutionary algorithm" benchmarked internally ([46:55](https://youtu.be/7T-gldvgfpo?t=2815)).

## Our analysis: layered context for Mahdi
- **Reliable AI:** fresh-session verification against a declared contract is the key reliability move; it addresses the self-review bias.
- **Software factory:** job = contract + trigger and pin the golden trace map directly to a factory's standing jobs. Compare [[We Let Our Financial Planners Write the Agents]] (batch 3) and [[Harness Engineering & Agent Surfaces]].
- **Personal brand:** the thesis that the 2021 best-prompter skill lasted 2–3 years while intent communication is permanent makes a strong essay hook.
- **Founder:** our own pipelines (transcript → note → publish) could be expressed as contracts with verifiers instead of procedural scripts.

## Key concepts
[[Declarative contracts]] · [[Contract composition]] · [[Meta-harness]] · [[Event-driven agents]] · [[Pinning the how]] · [[Adversarial review]]

## Open questions
- How does quality vary by model when the agent decides that the contract is met? (they acknowledge it does)
- What did the auditors and regulators conclude on quant docs? (still "another part of the battle")

## References
- Talk: https://www.youtube.com/watch?v=7T-gldvgfpo
- run.prose.md (hosted app)
