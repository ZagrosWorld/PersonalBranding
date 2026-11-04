---
title: "Agentic Sites"
speaker: Carlos Sanchez
company: Adobe
date: 2026-08-29
url: https://www.youtube.com/watch?v=jebp4V0vh30
batch: "Agents at Scale (Google & Edge)"
format: talk + demo (~20 min)
tags: [personalization, aem, edge-delivery, cerebras, gemma, rag, promptfoo, evals]
transcript: transcribeyoutube.com (499 segments)
---
Up: [[Agents at Scale (Google & Edge)]]

# Agentic Sites — Carlos Sanchez (Adobe)

## TL;DR
Adobe's "agentic sites" turn a site into a search box that assembles a **personalized page per visitor intent** in about a second.

Two design rules make this work:
1. **Don't generate the whole site.** Marketers "have a very strict brand guidelines", so the AI only picks and fills **pre-built content blocks**, using the whole site as a RAG corpus.
2. **Use very fast inference.** On Cerebras running Gemma 4, the demo showed "2,300 tokens per second" and an "LLM time is 1 second". "This is something that we only dreamed about before."

Because each site differs, they evaluate a set of prompts against many models and providers with **Promptfoo**, per site. A new customer URL becomes an agentic site "In less than an hour".

## Speaker & context
Carlos Sanchez works on Adobe Experience Manager and content management for big brands, with a background in open-source foundations ([0:50](https://youtu.be/jebp4V0vh30?t=50)).

## The problem
Intent-based personalization has to run in real time, stay on brand and not hallucinate. Typical cloud LLM latency is too slow for page loads. Full code generation breaks brand rules.

## Solution architecture
```mermaid
flowchart LR
  V[Visitor query / intent] --> BE[Backend<br/>Cloud/Cloudflare]
  BE --> RAG[(RAG over site corpus<br/>products · guides · blogs)]
  RAG --> LLM[Gemma 4 on Cerebras<br/>~2,300 tok/s]
  LLM -->|selects + fills| BL[Pre-built blocks<br/>hero · product cards · CTA]
  BL --> EDS[AEM Edge Delivery Services] --> Page[Personalized page ~1 s]
  Mk[Marketer strategy + analytics] -.-> LLM
  PF[Promptfoo evals<br/>prompts × models × providers] -.-> LLM
```

## Implementation details
- **Blocks, not free generation.** "different blocks on the site are customized depending on on what the user persona is. We don't want the the whole site to be generated … they they have a very strict brand guidelines. You don't want to just come up with our have some hallucinations there" ([2:30](https://youtu.be/jebp4V0vh30?t=150)).
- **Providers.** "we use Cerebras for fast inference or we can use also we tried bedrock and and a bunch of others" ([2:09](https://youtu.be/jebp4V0vh30?t=129)).
- **Per-site evals.** Quality "is very dependent on the site. So, we have a bunch of prompts, and we look uh, we run it across a huge variety of uh, models and providers, and then we look at the accuracy" ([5:01](https://youtu.be/jebp4V0vh30?t=301)). "Promptfoo allows you to evaluate … prompts against … multiple models, providers, and you can do local models" ([5:39](https://youtu.be/jebp4V0vh30?t=339)).
- **Speed demo.** "running on Cerebras on their very fast chips. Uh we get 2,300 tokens per second … the LLM time is 1 second. And again, 2,200 tokens per second" ([15:48](https://youtu.be/jebp4V0vh30?t=948)).
- **Onboarding.** "enter the URL. In less than an hour, you have an agentic site. I did this last week with the AI engineering site" ([17:00](https://youtu.be/jebp4V0vh30?t=1020)).

## Numbers
| Metric | Value | Source |
|---|---|---|
| Inference throughput | 2,200–2,300 tok/s | 15:48–16:01 |
| LLM time per page | ~1 s | 16:01 |
| New site onboarding | < 1 hour | 17:00 |
| "1.64 s total", "~15 prompts / 50+ models" | *Gemini-sourced, not verified* |

## What failed first
- Free-form page generation broke brand rules and hallucinated, so they moved to blocks.
- Slower providers were too slow for page loads, hence Cerebras.

## Lessons
1. Constrain generation to **design-system components**.
2. Latency is a product feature. Pick inference hardware with that in mind.
3. Build evals **per tenant or site**, not just once globally.
4. Make onboarding a pipeline so a demo takes under an hour.

## Verified quotes
> "This is something that we only dreamed about before." — 16:01

> "We don't want the the whole site to be generated." — 2:33

## Tools
Adobe Experience Manager, Edge Delivery Services, Cerebras, Gemma 4, Amazon Bedrock, Promptfoo, RAG.

## Open questions
Is the web dead, or will assistants render these blocks somewhere else (a TV, a chat)? Will brands trust on-the-fly generated imagery? *(Gemini-sourced framing)*

## Related
[[Agentic Video Editor for Mass Consumer]] · [[Document Context Layer for AI Agents]] · [[Agents Building Agents]]
