---
title: "Posts: Benchmarks vs reality"
note: "[[notes/benchmarks-vs-reality]]"
research: "[[research/benchmarks-vs-reality]]"
pillars: [evals-and-reliability, demo-vs-production, business-first-ai]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Benchmarks vs reality

Credit line: *Idea from IBM Technology's "LLM & AI Agent Benchmarks vs Reality: Why AI Applications Break": https://www.youtube.com/watch?v=nVImVgKpoOY*

## LinkedIn

**Hook options**
1. The model was #1 on the leaderboard. Users still waited too long, and half the answers could be wrong.
2. A leaderboard score is where testing starts, not where it ends.
3. Your users will benchmark your AI app whether you do or not.

**Post (≈230 words)**

> A leaderboard score is where testing starts, not where it ends.
>
> IBM Technology's video on benchmarks vs reality puts it well: the leaderboard tested one thing, production tests everything else.
>
> Every AI product trades off three things: accuracy, speed and cost. You usually get two. Evals are how you find out where you land before your users do.
>
> What that means in practice:
> → Test the model on your domain, not just public benchmarks.
> → If you use an LLM as a judge, check it against people who know the domain.
> → Measure speed with your real traffic: time to first token, total latency, how many users at once.
> → For agents, check each step: did it understand the request, pick the right tool, get the right data?
>
> And public benchmarks are shakier than they look:
> • OpenAI stopped reporting SWE-bench Verified in 2026. In its audit, 59.4% of 138 hard problems had flawed tests or descriptions, and frontier models had seen some of the tasks in training.
> • "The Leaderboard Illusion" (2025) showed some providers privately tested many variants on Chatbot Arena before publishing the best one, including 27 from Meta before Llama 4.
>
> So my rule: [FILL: your real rule, e.g. "no model ships until it passes our own test set at our latency target"].
>
> What's the first thing you test on a new model?
>
> Video: https://www.youtube.com/watch?v=nVImVgKpoOY

**Hashtags:** #LLMEvals #AIEngineering #GenerativeAI #AIReliability

## X single post

**Hook options**
1. A leaderboard score is a starting point, not the finish line.
2. #1 on the leaderboard. Slow and wrong in production.

**Post (≈225 chars)**
> A leaderboard score is a starting point, not the finish line.
> Test with your data, your traffic, your definition of success.
> Good breakdown from IBM Technology: https://www.youtube.com/watch?v=nVImVgKpoOY
> #LLMEvals

## X thread (7 posts)

**Hook options**
1. Your model was #1 on the leaderboard. Your app is still slow and wrong. Here's why. 🧵
2. Benchmarks vs production in 7 posts. 🧵

1/ Your model was #1 on the leaderboard. Your app is still slow and half-wrong.
The leaderboard tested one thing. Production tests everything else. 🧵

2/ Every AI app trades accuracy, speed and cost. You usually get two.
Evals tell you where you land, before users tell you.

3/ Model evals: known-answer tests, run-the-code tests, and LLM-as-judge for open answers.
Don't trust the judge until you've checked it against domain experts.

4/ System evals: time to first token, total latency, throughput.
Benchmark with your real token mix. A RAG app and a chatbot load a model very differently.

5/ Agents: check every step. Intent, tool choice, retrieval, safety.
Each link is a place it can break.

6/ Public benchmarks age. OpenAI dropped SWE-bench Verified in 2026: 59.4% of 138 audited problems had flawed tests or descriptions.
https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/

7/ Credit: IBM Technology, "LLM & AI Agent Benchmarks vs Reality"
https://www.youtube.com/watch?v=nVImVgKpoOY

**Hashtags (X):** #LLMEvals #AI

## Visual suggestion
The evaluation pyramid from [[notes/benchmarks-vs-reality]] (system performance at the base, domain evals at the top) with a red arrow labeled "where most teams start" pointing at the top. Or the accuracy-speed-cost triangle with "pick two".

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.

## Bonus post (built mainly from the new research)

**LinkedIn (≈160 words)**
> In 2025, METR ran a randomized study with 16 experienced open-source developers on 246 real tasks.
>
> With early-2025 AI tools, they took 19% longer.
> They expected to be 24% faster. Afterwards, they still believed they had been 20% faster.
>
> That gap between how AI feels and what it measurably does is the whole reason evals exist.
>
> Two caveats, to be fair: it was a specific setting (mature codebases the developers knew well), and METR has since said the result reflects early-2025 tools.
>
> The lesson isn't "AI makes you slower". It's "measure it". Feelings, demos and leaderboards are all weak evidence.
>
> On my team we [FILL: how you actually measure whether an AI tool or feature helps].
>
> Study: https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
> Update: https://metr.org/blog/2026-02-24-uplift-update/

**Hashtags:** #AIEngineering #LLMEvals #DeveloperProductivity
