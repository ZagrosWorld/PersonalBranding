---
title: "Posts: Trusting AI decisions"
note: "[[notes/problem-with-jev]]"
research: "[[research/problem-with-jev]]"
pillars: [evals-and-reliability, demo-vs-production]
status: draft, needs Mahdi's review and [FILL]s
---

# Posts: Trusting AI decisions

Credit line: *Idea from IBM Technology's "The Problem with Jev: Can You Trust AI Decisions?": https://www.youtube.com/watch?v=_yO_Q7qo0HQ*

## LinkedIn

**Hook options**
1. 97% confident. Based on what?
2. Confidence isn't evidence. And it definitely isn't proof.
3. The scariest AI failure isn't a crash. It's drifting 1% wrong while you trust it more.

**Post (≈209 words)**

> 'Contain the host. 97% confidence.' Great. Based on what?
>
> IBM Technology's security take on Jev, the System One decision model, is about the difference between a decision and its reason.
>
> An LLM gives you text. It might be wrong, but you can inspect it, challenge it, or have another model review it. A decision model gives you an answer and a probability. The number tells you how sure the model is. It doesn't tell you why.
>
> Why that matters in security:
> → Inputs are attack surface: altered logs, tampered metadata, poisoned training data
> → The model can be confidently wrong and still say 97%
> → The worst case is quiet drift: 1% more likely to approve the bad thing, while your trust keeps growing
>
> The answer isn't to avoid these models. It's to treat them as untrusted components:
> • Validate inputs and use independent signals
> • Split one big question into smaller, checkable ones
> • Audit logs and watch for drift
> • Send high-risk decisions to a human, verified independently
> • Never let the model be the only record of what happened
>
> The question isn't only 'can AI decide?' It's 'can I tell when it decided wrong, or was made to?'
>
> [FILL: how your team audits automated decisions]
>
> Video: https://www.youtube.com/watch?v=_yO_Q7qo0HQ

**Hashtags:** #AISecurity #ZeroTrust #AIGovernance #Observability

## X single post

**Hook options**
1. 97% confident. Based on what?
2. Confidence isn't evidence.

**Post (243 chars)**
> A probability is not an explanation.
> Treat AI decision models as untrusted: validate inputs, use independent signals, audit, watch drift, escalate high-risk calls.
> Verify, then trust.
> IBM Technology: https://www.youtube.com/watch?v=_yO_Q7qo0HQ

## X thread (6 posts)

**Hook options**
1. Can you trust an AI that just says '97%'? 🧵
2. Confidence isn't evidence. 🧵

1/ 'Contain the host, 97% confidence.' Can you trust that? 🧵

2/ LLMs give text to inspect and challenge. Decision models give a number. Confidence isn't evidence.

3/ Inputs are attack surface: altered logs, tampered metadata, poisoned data → confident garbage out.

4/ Worst case: quiet drift. 1% more likely to approve the bad thing while trust grows.

5/ Fix: treat the model as untrusted. Validate inputs, independent signals, audit, drift detection, human escalation.

6/ Split big questions into small verifiable ones. Never let the model be the only record.
Verify, then trust.
https://www.youtube.com/watch?v=_yO_Q7qo0HQ

**Hashtags (X):** #AISecurity #ZeroTrust

## Visual suggestion
A Magic 8-Ball showing '97%' next to an empty evidence folder labelled 'why?'.

## Best posting time
- LinkedIn: Tue-Thu, 11:30 Tehran time (09:00 CET) or 17:30 Tehran time (09:00 US Eastern). [FILL: main audience region]
- X: 17:30-19:30 Tehran time.
