---
title: "Posts: Jev: System One decisions"
note: "[[notes/what-is-jev]]"
research: "[[research/what-is-jev]]"
pillars: [business-first-ai, evals-and-reliability]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Jev: System One decisions

Credit line: *Idea from IBM Technology's "What Is Jev? The AI Model That Doesn't Generate Text": https://www.youtube.com/watch?v=YGgNBcIgI4s*

## LinkedIn

**Hook options**
1. Not every AI decision needs a paragraph. Some just need a number you can trust.
2. If a model says 80%, it should be right 80% of the time. That's the whole idea.
3. Is this a refund request? You don't need an LLM to write an essay about it.

**Post (≈192 words)**

> Not every AI decision needs a paragraph. Sometimes you just need a number you can trust.
>
> IBM Technology explains Jev from TypeSafe, a 'System One' model. It doesn't write text. You give it questions with fixed options, and it returns a probability for each one.
>
> Example: a customer writes 'I was charged twice this month.' Three questions go in one request:
> → Refund request? 0.9
> → Which team? Billing 0.85
> → Urgency? High
>
> The key idea is calibration. Human-feedback training can make models sound confident even when they're wrong. Jev is trained so that when it says 80%, it's right about 80% of the time.
>
> That makes thresholds possible:
> • Above 0.9: send straight to the refund queue
> • 0.1 to 0.9: a human checks
> • Below 0.1: no action
> The costlier the mistake, the higher you set the bar.
>
> Then let an LLM do the slow part, like writing the reply.
>
> A caution: TypeSafe reports 193.6x faster and 444.6x cheaper on its own evals, and says those are at the high end. Test it on your own decisions first.
>
> [FILL: a classification step in your stack that could use calibrated scores]
>
> Video: https://www.youtube.com/watch?v=YGgNBcIgI4s

**Hashtags:** #AI #MachineLearning #AIEngineering #Automation

## X single post

**Hook options**
1. Some AI decisions just need a calibrated number.
2. System One AI: decide, don't write.

**Post (235 chars)**
> Jev (TypeSafe) doesn't write text. It picks from your options and returns calibrated probabilities.
> >0.9 auto, 0.1-0.9 human, <0.1 ignore.
> Let an LLM handle the slow thinking.
> IBM Technology: https://www.youtube.com/watch?v=YGgNBcIgI4s

## X thread (6 posts)

**Hook options**
1. An AI model that doesn't generate text. 🧵
2. System One vs System Two AI. 🧵

1/ An AI model that doesn't generate text: Jev. 🧵

2/ Kahneman's System One = fast judgment calls. Most decisions inside software are like that: refund? which team? how urgent?

3/ Jev takes questions with fixed options and returns a probability for each, all at once. No token-by-token JSON.

4/ Trained for calibration (RLCD): if it says 80%, it should be right about 80% of the time.

5/ Thresholds: >0.9 auto-route, 0.1-0.9 human review, <0.1 ignore. Raise the bar as mistakes get costlier.

6/ Limits: text only, weak at math, can be tricked by hidden instructions. Pair it with an LLM.
https://www.youtube.com/watch?v=YGgNBcIgI4s

**Hashtags (X):** #AI #Calibration

## Visual suggestion
A calibration plot with the diagonal line, beside a 0-to-1 slider split into auto / human / ignore zones.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
