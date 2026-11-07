---
title: "Agents That Self Improve While You Sleep"
speaker: ["Fuad Ali"]
company: Arize AI
date: 2026-10-26
url: https://www.youtube.com/watch?v=UGuNt2_Oz8s
batch: "Self-Improving Agents"
format: workshop (~53 min, demo-led, extended Q&A with answers only captioned)
tags: [self-improving-agents, arize, signal, living-fixtures, evals, decision-models, agent-experiments, human-in-the-loop, workshop, vendor-talk]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Self-Improving Agents]]

# Agents That Self Improve While You Sleep — Fuad Ali (Arize AI)

**Identity:** captioned as "Fouad Ali" ([0:15](https://youtu.be/UGuNt2_Oz8s?t=15)), a product manager at Arize. The spelling Fuad is from the metadata. It's the same speaker as [[Building Self-Learning Loops for Your Agent — Fuad Ali, Arize AI]], with the same Wonder Toys demo but a different planted-bug narrative.

**Caption problems:**
- Arise / Rise / Auri mean Arize.
- "Lower" ([22:23](https://youtu.be/UGuNt2_Oz8s?t=1343)-ish) likely means Laurie/Lori.
- decision one / wall models mean decision models; the exact product meaning is unverified.
- "post talk" means post hoc.
- "R back" means RBAC.

**Unverified claims:**
- the Canadian "dealership" anecdote ([3:06](https://youtu.be/UGuNt2_Oz8s?t=186))
- the spam-test numbers
- the 88.9% threshold, which is his own demo

**Coverage:** all 1,552 available caption segments (0:01–52:57) were read. The only caption-free stretch of 10 s or more is 0:01–0:12. In the Q&A from about 40:30, the audience questions aren't captioned, so the topics below are inferred from his answers. The UI is on screen only.

## TL;DR
- **Problem:** agents are non-deterministic and there are thousands of them. A PagerDuty alert at "4:00 a.m." ([2:42](https://youtu.be/UGuNt2_Oz8s?t=162)): "We sell zero board games" ([2:53](https://youtu.be/UGuNt2_Oz8s?t=173)).
- **"Five boxes" of maturity** ([5:48](https://youtu.be/UGuNt2_Oz8s?t=348)):
  1. tracing
  2. evals
  3. someone (or an agent) reading traces
  4. saving failures as a "regression test" ([7:14](https://youtu.be/UGuNt2_Oz8s?t=434))
  5. proving the fix works
- **Flow:** trace → Signal → failure dataset → proposed eval → fix → experiment → human review and merge.
- **Signal** runs "every 6 hours" by default ([12:30](https://youtu.be/UGuNt2_Oz8s?t=750)), reads traces and source code, and clusters issues.
  - Demo: "redundant search retries" ([25:09](https://youtu.be/UGuNt2_Oz8s?t=1509)). A PR session where "the agent worked for 6 minutes" ([15:23](https://youtu.be/UGuNt2_Oz8s?t=923)) found that categories are "lowercase hyphenated" slugs while the LLM passed title case ([15:35](https://youtu.be/UGuNt2_Oz8s?t=935)). The result was full-catalogue scans and latency "up to 14 17 seconds" ([15:55](https://youtu.be/UGuNt2_Oz8s?t=955)).
  - It also caught an "orphan" spans issue ([25:00](https://youtu.be/UGuNt2_Oz8s?t=1500)), which was his own instrumentation mistake.
  - It keeps "one ticket per problem" ([18:35](https://youtu.be/UGuNt2_Oz8s?t=1115)) with dedupe.
  - Managed agents studio: templates such as a "cost agent" ([16:36](https://youtu.be/UGuNt2_Oz8s?t=996)), custom agents with skills (GitHub, RBAC, Datadog), and sandboxes such as "Modal, Daytona, E2B" ([17:41](https://youtu.be/UGuNt2_Oz8s?t=1061)). Triggers can be a schedule or an alert, e.g. latency "above 10 seconds" ([18:06](https://youtu.be/UGuNt2_Oz8s?t=1086)).
- **Living fixtures** ([19:14](https://youtu.be/UGuNt2_Oz8s?t=1154)–[19:26](https://youtu.be/UGuNt2_Oz8s?t=1166)): failure datasets that grow with production. Analogy: learning to ride a bike; he "broke my foot" 2 months ago ([20:08](https://youtu.be/UGuNt2_Oz8s?t=1208)).
- **Eval types:**
  - code checks (cheap)
  - LLM-as-judge (sampled)
  - "agent as a judge" ([21:56](https://youtu.be/UGuNt2_Oz8s?t=1316)), the most expensive
  - "decision models" ([22:23](https://youtu.be/UGuNt2_Oz8s?t=1343)), new "a month-ish" and cheap, returning typed choices and confidence
- **Human leverage points:**
  - "validating the fix" ([23:50](https://youtu.be/UGuNt2_Oz8s?t=1430))
  - curating datasets, kept manual on purpose
  - eval design ("imparting your taste")
  - merging, deploying and promoting
- **Evals have a lifecycle:** you can create one with one click via Alex from Signal evidence, and later "retire that eval" ([26:43](https://youtu.be/UGuNt2_Oz8s?t=1603)) when it's codified or always passing ("99.999%", [36:57](https://youtu.be/UGuNt2_Oz8s?t=2217)).
- **Experiments:** prove the fix isn't "slop code" ([27:11](https://youtu.be/UGuNt2_Oz8s?t=1631)) and that nothing else broke.
  - Rerun the agent over the "living fixture of failure" cases ([28:34](https://youtu.be/UGuNt2_Oz8s?t=1714)); the threshold "88.9%" ([28:49](https://youtu.be/UGuNt2_Oz8s?t=1729)) was his choice. Signal can do this through the CLI and also check other evals for regressions.
  - Open issues are external dependencies ("mock DB", [35:21](https://youtu.be/UGuNt2_Oz8s?t=2121)) and the "harbors of the world" ([35:05](https://youtu.be/UGuNt2_Oz8s?t=2105)).
- **Confidence routing:** in a spam test, routing the 4.6% of cases with 0.3–0.7 confidence to people ([33:52](https://youtu.be/UGuNt2_Oz8s?t=2032)) left the rest at "99.5%" accuracy ([34:00](https://youtu.be/UGuNt2_Oz8s?t=2040)).
- **Vision:** "almost zero human" involvement until UI testing ([34:53](https://youtu.be/UGuNt2_Oz8s?t=2093)). There's also "eval alignment" ([37:12](https://youtu.be/UGuNt2_Oz8s?t=2232)). "Just because you can automate something doesn't mean it should be automated" ([39:22](https://youtu.be/UGuNt2_Oz8s?t=2362)).

## Q&A (answers only captioned)
1. **How do you evaluate?** "codifying qualitative decisions is very" hard ([41:06](https://youtu.be/UGuNt2_Oz8s?t=2466)). One example would "overfit" ([41:55](https://youtu.be/UGuNt2_Oz8s?t=2515)). For Alex's filter generation, he looks at whole sessions (re-asks, extra filters) plus PM annotations, then optimizes the eval prompt for the cheapest model.
   - Ask whether a 0.1% failure is "catastrophic" ([44:00](https://youtu.be/UGuNt2_Oz8s?t=2640)).
   - Make fixture evals "non-optional checks" in CI/CD ([44:50](https://youtu.be/UGuNt2_Oz8s?t=2690)) and sample production.
2. **Evaluating Signal itself:** run "Signal on top of Signal" ([46:43](https://youtu.be/UGuNt2_Oz8s?t=2803)). Proxy metrics include PR "merge rate" ([47:42](https://youtu.be/UGuNt2_Oz8s?t=2862)). Beyond that there are diminishing returns, or you're just "pretending you're increasing shareholder" value ([48:12](https://youtu.be/UGuNt2_Oz8s?t=2892)).
3. **Decision models:** low latency enables execution-time routing, cheaper evals mean more adoption, and they make "on-device" ([49:21](https://youtu.be/UGuNt2_Oz8s?t=2961)) and "multimodal" evals ([49:30](https://youtu.be/UGuNt2_Oz8s?t=2970)) possible.
4. **Custom agents and skills:** yes, e.g. Datadog. Avoid "flooding context" ([50:52](https://youtu.be/UGuNt2_Oz8s?t=3052)).
5. **Cost and ROI:** "it depends". Signal's own cost is visible (e.g. an $8 agent vs "20 bucks" to improve it, [51:35](https://youtu.be/UGuNt2_Oz8s?t=3095)). Levers: how many skills, eval sampling, or exporting to coding agents with a "subsidized" cost ([52:33](https://youtu.be/UGuNt2_Oz8s?t=3153)).

## Architecture
```mermaid
flowchart LR
  APP[Wonder Toys agent] --> TR[Arize AX traces]
  TR --> SIG[Signal every 6 hours or on alert]
  REPO[GitHub repo] --> SIG
  SIG --> TICK[One ticket per problem]
  TICK --> EVAL[Eval created via Alex]
  TICK --> FIX[PR with fix]
  TICK --> FIXT[Living fixture dataset, human curated]
  FIXT --> EXP[Experiment rerun with v2]
  EVAL --> EXP
  FIX --> EXP
  EXP --> HUM[Human validates, merges, promotes]
  EVAL --> TR
```

## Evidence
- A demo with a planted bug and his own thresholds. The spam-test figures come without a stated source.

## Lessons
- Keep humans at a few high-leverage points: validation, curation, eval taste.
- Retire evals to control cost.
- Route low-confidence cases to annotation queues.

## Quotes
- "doesn't mean it should be automated" ([39:22](https://youtu.be/UGuNt2_Oz8s?t=2362))
- "one ticket per problem" ([18:35](https://youtu.be/UGuNt2_Oz8s?t=1115))

## Our analysis: layered context for Mahdi
- **Software factories:** living fixtures plus eval retirement are a lifecycle model for test suites in self-improving systems.
- **Librarian lens:** weeding the collection = retiring evals; accessioning = curating fixtures.
- **Caution:** it's a vendor workshop. His admission that there's no ground truth beyond merge rate is valuable.

## Key concepts
[[Self-improving agents]] · [[Living fixtures]] · [[Regression tests]] · [[LLM as judge]] · [[Agent as a judge]] · [[Decision models]] · [[Agent experiments]] · [[Confidence routing]] · [[Arize Signal]] · [[Human in the loop]]

## Open questions
- What are decision models exactly, and how were their confidence scores benchmarked?

## References
- Talk: https://www.youtube.com/watch?v=UGuNt2_Oz8s
