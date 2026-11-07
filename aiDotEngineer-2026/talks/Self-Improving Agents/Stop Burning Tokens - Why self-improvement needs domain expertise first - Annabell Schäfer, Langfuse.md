---
title: "Stop Burning Tokens: Why self-improvement needs domain expertise first"
speaker: ["Annabell Schäfer"]
company: Langfuse
date: 2026-07-18
url: https://www.youtube.com/watch?v=eAXxdtNlK04
batch: "Self-Improving Agents"
format: talk with experiment results (~17.5 min, slides, no Q&A)
tags: [self-improvement, prompt-optimization, target-functions, evals, error-analysis, classification, domain-experts, langfuse]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Stop Burning Tokens: Why self-improvement needs domain expertise first — Annabell Schäfer (Langfuse)

**Identity:** self-stated: "Annabelle", a "growth engineer at" Langfuse ([0:02](https://youtu.be/eAXxdtNlK04?t=2)), captioned "Lenfuse". The name spelling is from the metadata.

**Caption problems,** flagged and not corrected:
- "Boris Journey" ([0:29](https://youtu.be/eAXxdtNlK04?t=29)) is likely Boris Cherny.
- "Kapathy" means Karpathy.
- "archive papers" means arXiv.
- "GPD5 for nano" ([4:12](https://youtu.be/eAXxdtNlK04?t=252)) means GPT-5.4 nano or GPT-5 nano; it's ambiguous.
- "cloud us 4.8" ([4:28](https://youtu.be/eAXxdtNlK04?t=268)) means Claude Opus 4.8, as captioned.
- "GPT54 prompting guide" is as captioned.

**Coverage:** all 473 available caption segments (0:00–17:35) were read. There are no caption-free stretches of 10 s or more. The Langfuse screenshots and the prompt diff are on slides only.

## TL;DR
- **Context:** "It is June 2026" ([0:24](https://youtu.be/eAXxdtNlK04?t=24)), and the internet is all about loops: Boris (Cherny), Peter Steinberger ([0:33](https://youtu.be/eAXxdtNlK04?t=33)), Karpathy's autoresearch.
  - Coding loops work because there's a clear target: "does the code compile" ([1:01](https://youtu.be/eAXxdtNlK04?t=61)).
  - In other domains (medical compliance, healthcare, chatbots), targets are unclear, and any target you give an agent is "always incomplete" ([1:37](https://youtu.be/eAXxdtNlK04?t=97)).
  - Teams that invest in capturing what they want, as target functions and evaluators, improve continuously and ship with confidence.
- **Experiment, with the clearest possible target:** "single label classification" ([2:53](https://youtu.be/eAXxdtNlK04?t=173)) of arXiv papers ([3:40](https://youtu.be/eAXxdtNlK04?t=220)) by title and abstract against the author's primary label.
  - Data: "200" fit ([3:58](https://youtu.be/eAXxdtNlK04?t=238)), 100 validate, "300 in a test" set ([4:03](https://youtu.be/eAXxdtNlK04?t=243)).
  - Agent: a flat label-list prompt on a small model (GPT-5.x "nano", [4:12](https://youtu.be/eAXxdtNlK04?t=252)).
  - Optimizer: Claude Code with Opus "4.8" ([4:28](https://youtu.be/eAXxdtNlK04?t=268)), the "GPT54 prompting guide" ([4:34](https://youtu.be/eAXxdtNlK04?t=274)) and a "task MD" ([4:37](https://youtu.be/eAXxdtNlK04?t=277)).
  - **Loop:**
    1. Baseline on fit and validate.
    2. Per-item scoring and error analysis on fit (confused pairs, "error clusters", [5:03](https://youtu.be/eAXxdtNlK04?t=303)).
    3. Propose a fix for the biggest error category.
    4. Accept only if validation improves.
    5. Stop at "15 runs" ([6:35](https://youtu.be/eAXxdtNlK04?t=395)) or "92%" accuracy ([6:37](https://youtu.be/eAXxdtNlK04?t=397)).
    6. A final test run. The test-set link was deliberately not given to the agent.
- **Results:**
  - "68%" baseline ([7:15](https://youtu.be/eAXxdtNlK04?t=435)) → "83%" by iteration 3–4 ([7:19](https://youtu.be/eAXxdtNlK04?t=439)), then a plateau around 80%. That's "a 15% uptake" ([7:07](https://youtu.be/eAXxdtNlK04?t=427)).
  - Test: "80.2%" ([7:58](https://youtu.be/eAXxdtNlK04?t=478)).
  - The ceiling likely reflects authors' creative freedom in choosing labels.
- **Key finding:** "the first iteration immediately gained" about 10% ([8:12](https://youtu.be/eAXxdtNlK04?t=492)), "from 68% to 78%" ([10:10](https://youtu.be/eAXxdtNlK04?t=610)).
  - Opus's reasoning: "we have 64 errors" ([10:16](https://youtu.be/eAXxdtNlK04?t=616)), dominant patterns, the most-confused pair, then a hypothesis.
  - It worked because the failure signal was clear, the data was plentiful (200 items) and there were only "10 labels" ([10:59](https://youtu.be/eAXxdtNlK04?t=659)).
  - The prompt changes: a general classification approach, rules for similar classes, prefer specific over broad, and examples of confused pairs. The "loop added rules and" examples ([9:33](https://youtu.be/eAXxdtNlK04?t=573)), where she would have added label descriptions.
- **Generalizing:** most real targets aren't yes/no, and LLM judges are "nondeterministic" ([11:52](https://youtu.be/eAXxdtNlK04?t=712)).
  - Generic 0–1 scores like "correctness or" helpfulness ([12:22](https://youtu.be/eAXxdtNlK04?t=742)) are "rather low signal" ([12:37](https://youtu.be/eAXxdtNlK04?t=757)) unless every score level is defined.
  - Use specific binary criteria instead:
    - grounded in the "knowledge base yes no" ([13:24](https://youtu.be/eAXxdtNlK04?t=804)), checked against retrieved context
    - brand-voice checks, e.g. not translating the company name "to Spanish" ([13:51](https://youtu.be/eAXxdtNlK04?t=831))
    - categorizing "known failure" modes ([13:59](https://youtu.be/eAXxdtNlK04?t=839))
- **How to get there:**
  1. Work with "your experts" ([15:07](https://youtu.be/eAXxdtNlK04?t=907)): encode expertise as examples, review sample runs, ask why.
  2. Review production data "as a human" ([15:58](https://youtu.be/eAXxdtNlK04?t=958)), not only with coding agents.
  3. Build in validation against overfitting and give the loop "an escape hatch" ([17:02](https://youtu.be/eAXxdtNlK04?t=1022)) instead of "burning tokens" ([17:06](https://youtu.be/eAXxdtNlK04?t=1026)).

## Architecture
```mermaid
flowchart LR
  FIT[Fit set 200] --> RUN[Run prompt on small model]
  RUN --> EA[Error analysis, clusters, confused pairs]
  EA --> OPT[Claude Code Opus proposes prompt change]
  OPT --> VAL[Validate set 100]
  VAL -->|improved| ACC[Accept]
  VAL -->|not improved| REJ[Reject]
  ACC --> STOP{15 runs or 92 percent}
  STOP --> TEST[Test set 300 held out]
```

## Evidence
- One experiment on one dataset, with numbers as reported. The "15%" uptake is percentage points from 68% to 83%.

## Lessons
- Self-improvement needs a high-signal target. Binary, domain-specific criteria beat generic scores.
- Hold out a test set and give the optimizer an escape hatch.

## Quotes
- "the first iteration immediately gained" ([8:12](https://youtu.be/eAXxdtNlK04?t=492))
- "an escape hatch" ([17:02](https://youtu.be/eAXxdtNlK04?t=1022))

## Q&A
None.

## Our analysis: layered context for Mahdi
- **Beginner:** an AI can tune its own instructions, but only if you can tell it clearly when it's right.
- **Librarian lens:** classification with a controlled vocabulary is classic cataloguing. The finding that prefer the more specific label was learned is familiar subject-indexing practice.
- **Reliable AI:** the fit/validate/test discipline is the transferable core.

## Key concepts
[[Self-improving agents]] · [[Target functions]] · [[Error analysis]] · [[Prompt optimization]] · [[Binary evaluators]] · [[Train validation test split]] · [[Domain experts]]

## Open questions
- How does the loop behave with noisy LLM-judge targets?

## References
- Talk: https://www.youtube.com/watch?v=eAXxdtNlK04
