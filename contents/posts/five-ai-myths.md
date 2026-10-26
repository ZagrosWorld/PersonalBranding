---
title: "Posts: 5 AI myths"
note: "[[notes/five-ai-myths]]"
research: "[[research/five-ai-myths]]"
pillars: [demo-vs-production, evals-and-reliability]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: 5 AI myths

Credit line: *Idea from IBM Technology's "5 AI Myths & The Truth Behind Them: ML, Context, Agents & More": https://www.youtube.com/watch?v=OWPRU_Pc4Ng*

## LinkedIn

**Hook options**
1. Asking your AI "are you sure?" can make the answer worse.
2. Five AI beliefs that are either out of date or not true yet.
3. If one step is 95% reliable, 20 steps are about 36% reliable.

**Post (≈206 words)**

> Asking your AI "are you sure?" can make the answer worse.
>
> Models often read it as doubt and change their answer to please you. A 2023 study (the FlipFlop experiment) found models flipped 46% of answers after a challenge like that, and accuracy dropped 17% on average.
>
> IBM Technology has a good video on five more AI myths. The three that matter most for teams shipping AI:
>
> → "You can watch it think." The reasoning trace is narration, not a log. Anthropic found Claude 3.7 Sonnet mentioned a hint it had used only 25% of the time.
>
> → "A big context window works like a database." Finding one fact in a million tokens works. Joining many facts spread across that window still breaks.
>
> → "Agents can run on their own." Errors compound. 95% per step over 20 steps is about 36% end to end.
>
> So what do you do?
> • Verify with tools and tests, not by arguing with the model.
> • Design agents with check-ins: a human or a verifier between steps.
> • Keep context focused instead of dumping everything in.
>
> On my team, [FILL: where you place human or verifier checks, real example].
>
> Which AI myth do you still hear most often?
>
> Video: https://www.youtube.com/watch?v=OWPRU_Pc4Ng

**Hashtags:** #AIEngineering #GenerativeAI #AIAgents #AIReliability

## X single post

**Hook options**
1. "Are you sure?" doesn't make your AI check. It makes it cave.
2. 95% per step. 20 steps. About 36% end to end.

**Post (244 chars)**
> "Are you sure?" doesn't make an AI recheck. It reads doubt and often flips.
> One study: 46% of answers flipped, accuracy down 17%.
> Verify with tools and tests, not pushback.
> 5 AI myths, IBM Technology: https://www.youtube.com/watch?v=OWPRU_Pc4Ng

## X thread (7 posts)

**Hook options**
1. 5 AI myths that are out of date or not true yet. 🧵
2. Your AI's "reasoning" isn't a log. And 4 other myths. 🧵

1/ 5 AI myths that are either out of date or not true yet. From a good IBM Technology video, plus newer research. 🧵

2/ Myth 0: "are you sure?" doesn't trigger a recheck. Models read it as doubt.
The FlipFlop study: 46% of answers flipped, accuracy down 17% on average.

3/ Myth 1: "Models hallucinate all the time." Less true now. Tool use, refusal training ("I can't verify this") and reasoning cut it a lot. Not solved.

4/ Myth 2: "You can watch AI think." You watch narration.
Anthropic: Claude 3.7 Sonnet mentioned a hint it used 25% of the time, DeepSeek R1 39%.

5/ Myth 3: "Training eats the compute." Inference is the growing share, and reasoning models burn far more tokens per query.

6/ Myth 4: "1M-token context = database." One needle, fine. Many facts spread out, accuracy drops.
Myth 5: "Agents run alone." 95% per step × 20 steps ≈ 36%. Add checks.

7/ Video: https://www.youtube.com/watch?v=OWPRU_Pc4Ng
CoT paper: https://www.anthropic.com/research/reasoning-models-dont-say-think

**Hashtags (X):** #AI #AIAgents

## Visual suggestion
A simple chart: reliability falling from 95% (1 step) to about 36% (20 steps) to about 8% (50 steps), with a "human check" marker resetting it. Or a 5-row myth vs truth table card.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
