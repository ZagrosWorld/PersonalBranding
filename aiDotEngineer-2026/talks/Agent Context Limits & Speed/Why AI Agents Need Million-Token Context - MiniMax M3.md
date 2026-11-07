---
title: "Why AI Agents Need Million-Token Context"
speaker: [Thomas Wolf, Olive Song]
company: Hugging Face (host) + MiniMax
date: 2026-09-04
url: https://www.youtube.com/watch?v=5Cxe5dv2Xlw
batch: "Agent Context Limits & Speed"
format: fireside interview (~20 min)
tags: [long-context, sparse-attention, msa, native-multimodality, open-weights, minimax-m3, research-culture]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Why AI Agents Need Million-Token Context — Thomas Wolf (Hugging Face) with Olive Song (MiniMax)

Coverage (audit 2026-11-07): all 560 caption segments, 0:01–20:32, read end to end from the saved JSON.

## TL;DR
- MiniMax M3 is an open-weights MoE with a working 1M-token context, coding and agentic ability, and **native multimodality** (image and video) trained from the first step.
- Long context matters for agents because tool responses and multi-round interaction overflow short windows. Earlier MiniMax-01/M1 handled 10M tokens but were not agentic.
- **MiniMax Sparse Attention (MSA):** an index branch selects which context blocks matter, and a sparse-attention branch computes only over those blocks. It was designed by an intern.
- Native multimodality from step 1: adapters added after text pretraining hurt text performance, and mid-pretraining recipes are recipe-sensitive. Early-fusion collapse was solved with ViT work, interleaved natural data, cleaning and reward modeling.
- Culture: anyone can propose a project after a release and others join; internal research harnesses automate workflows. "Is M3 building M4 already?" "Um building M3.1."

## The problem
"when, you know, the agent is interacting with the whole environment and getting all the tool responses, getting multi rounds the like shorter context wouldn't be enough to perform the complex task" ([4:14](https://youtu.be/5Cxe5dv2Xlw?t=254)). On the other side, full attention cost grows with the square of length (Wolf's "N square" framing).

## Solution architecture
```mermaid
flowchart LR
  CTX[1M-token context<br/>tool outputs, multi-round history, video] --> IDX[Index branch<br/>select relevant blocks]
  IDX --> SEL[Selected blocks]
  SEL --> SPA[Sparse attention branch<br/>compute only on selected blocks]
  SPA --> OUT[Model output]
  subgraph Training[Native multimodal pretraining from step 1]
    VIT[ViT work] --> PT[Interleaved natural text+image+video data,<br/>cleaning, masking, reward modeling]
  end
  Training --> CTX
```

## Additional source detail (audit)
- **Format and guest** ([0:01](https://youtu.be/5Cxe5dv2Xlw?t=1)–[1:40](https://youtu.be/5Cxe5dv2Xlw?t=100)): Thomas Wolf (co-founder and chief science officer, Hugging Face) interviews the MiniMax researcher ("Olive"/"Alif" in the captions). She did a PhD at NYU in Yann LeCun's lab on JEPA, then chose MiniMax over Hugging Face. Wolf groups MiniMax with DeepSeek, Moonshot (Kimi) and GLM as China's "AI dragons". He excludes "Fable" from his leaderboard ranking "because nobody can use it".
- **Multimodality claim** ([3:01](https://youtu.be/5Cxe5dv2Xlw?t=181)–[3:20](https://youtu.be/5Cxe5dv2Xlw?t=200)): Wolf says it is "still, I think, the only top five" open model that is multimodal.
- **Efficiency** ([7:00](https://youtu.be/5Cxe5dv2Xlw?t=420)–[7:40](https://youtu.be/5Cxe5dv2Xlw?t=460)): Wolf notes M3 is cheap thanks to sparse attention and its size. He speculates that OpenAI halved its inference bill through attention efficiencies ("we don't know how"). She sees more room in architecture and inference optimization.
- **Larger models** ([13:00](https://youtu.be/5Cxe5dv2Xlw?t=780)–[13:20](https://youtu.be/5Cxe5dv2Xlw?t=800)): she says "definitely" to going past a trillion parameters.
- **Origin** ([14:00](https://youtu.be/5Cxe5dv2Xlw?t=840)–[15:00](https://youtu.be/5Cxe5dv2Xlw?t=900)): a model that understands and outputs all modalities was the CEO's plan "on the first day", before ChatGPT. Apps came later so people without API access could experience the models. MiniMax began open-sourcing on Hugging Face about 18 months earlier.
- **Open source stance** ([15:55](https://youtu.be/5Cxe5dv2Xlw?t=955)–[16:25](https://youtu.be/5Cxe5dv2Xlw?t=985)): the research team's plan is to keep open-sourcing, because community feedback and PRs flow into later versions. Wolf raises the revenue question, and she gives no business-model detail.
- **Multimodal agent use cases** ([17:30](https://youtu.be/5Cxe5dv2Xlw?t=1050)–[18:30](https://youtu.be/5Cxe5dv2Xlw?t=1110)): reading PowerPoints or unstructured reports, acting on a long video, and possibly learning from YouTube tutorials ("Yeah... I think so").
- **Internal automation** ([18:40](https://youtu.be/5Cxe5dv2Xlw?t=1120)–[19:20](https://youtu.be/5Cxe5dv2Xlw?t=1160)): own research harnesses automate "a lot of our workflows". Frontier models are pursuing kernel optimization ("coronal organizations" in captions) and automated data building, which she says M3 is good at.
- **What excites her** ([19:50](https://youtu.be/5Cxe5dv2Xlw?t=1190)–[20:15](https://youtu.be/5Cxe5dv2Xlw?t=1215)): multi-agent systems and model routing.

## Numbers (speaker claims)
- M3: "around 400 billion total parameters and 20 billion activated" ([2:07](https://youtu.be/5Cxe5dv2Xlw?t=127)). Later stated as "428 billion parameters, 23 active billion" ([12:33](https://youtu.be/5Cxe5dv2Xlw?t=753)); the second figure is more precise.
- 1M-token context; MiniMax-01/M1 did "10 million token context" tasks ([4:14](https://youtu.be/5Cxe5dv2Xlw?t=254)).
- GPT-2 context was 1,024 (Wolf).
- MiniMax apps: "more than 300 million people around 200 countries" and "over a million companies" ([14:38](https://youtu.be/5Cxe5dv2Xlw?t=878)).
- Wolf: about "64 neo labs" exist; M3 was #4 on the leaderboard he cited, framed as a top open model. Those are host claims.

## What failed / tried first
- Adding vision adapters after text pretraining "would actually harm the text performance" ([10:27](https://youtu.be/5Cxe5dv2Xlw?t=627)).
- Mid-pretraining multimodal training is "recipe sensitive" and doesn't scale its conclusions to larger models.
- Training from step 1 often collapses "after a couple of steps"; they say they solved it ([12:01](https://youtu.be/5Cxe5dv2Xlw?t=721)).

## Lessons
- For agents, long context is about accumulated environment interaction, not about dumping in books.
- Sparse attention with a learned selection stage is the scaling path they bet on.
- Decide modality early: retrofitted vision degrades both modalities.
- Open research culture: interns with real access; open-sourcing brings community PRs and feedback.

## Quotes
- "longer context actually unlocks a lot of capabilities especially when interacting" ([4:14](https://youtu.be/5Cxe5dv2Xlw?t=254))
- "the architecture was actually designed by an intern" ([7:53](https://youtu.be/5Cxe5dv2Xlw?t=473))
- "we call it native multimodality" ([10:27](https://youtu.be/5Cxe5dv2Xlw?t=627))

## Tools and companies
MiniMax (M3, MiniMax-01, M1, MSA), Hugging Face, GLM / Zhipu, DeepSeek, Moonshot (Kimi), OpenAI, flash attention, ViT. Jeff Dean was mentioned pitching "a trillion token attention".

## Q&A
This was an interview format. The community asks were feedback on multimodal flaws and feature requests such as thinking effort ([16:42](https://youtu.be/5Cxe5dv2Xlw?t=1002)).

## Our analysis: layered context for Mahdi
- **Reliable AI:** this is the counterpoint to [[Why More Context Makes Your Agent Dumber]] and [[Stop Babysitting Your Agents - Context Engines]]. A big window holds the trajectory, but retrieval or selection still decides what matters, which is essentially what MSA's index branch does inside the model.
- **Software factory:** cheap open-weights 1M-context models can make long agent runs affordable; worth benchmarking in sim (see [[SimulationMaxxing - How Nubank Ships Agents 20x Faster]]).
- **Personal brand:** a story for posts: an intern designed the attention architecture.
- **Founder:** native video understanding could power watch-this-tutorial-and-act features.
- **Caveat:** no long-context quality benchmarks were discussed in the talk.

## Key concepts
[[MiniMax Sparse Attention]] · [[Long-context agents]] · [[Native multimodality]] · [[Mixture of experts]] · [[Open-weights models]]

## Open questions
- How does M3 do on long-context reasoning benchmarks, as opposed to needle-in-a-haystack? (not covered)
- What is the latency and cost at the full 1M tokens? (not quantified)

## References
- Talk: https://www.youtube.com/watch?v=5Cxe5dv2Xlw
- MiniMax M3 model card on Hugging Face (mentioned)
