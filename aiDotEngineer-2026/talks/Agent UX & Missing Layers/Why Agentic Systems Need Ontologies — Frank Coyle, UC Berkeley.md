---
title: "Why Agentic Systems Need Ontologies"
speaker: ["Frank Coyle"]
company: UC Berkeley
date: 2026-07-22
url: https://www.youtube.com/watch?v=Sir59K8ZDPU
batch: "Agent UX & Missing Layers"
format: talk (~21 min, no Q&A)
tags: [ontologies, knowledge-graphs, neuro-symbolic-ai, rdfs, owl, validation, guardrails, agent-loops]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent UX & Missing Layers]]

# Why Agentic Systems Need Ontologies — Frank Coyle (UC Berkeley)

Self-introduced: "my name is Frank Coyle" ([0:15](https://youtu.be/Sir59K8ZDPU?t=15)), educator teaching at Berkeley, "30, 35 years" in computer science ([0:24](https://youtu.be/Sir59K8ZDPU?t=24)). Caption issues: "Von Quine" = W. V. O. Quine; "web object language" ([19:03](https://youtu.be/Sir59K8ZDPU?t=1143)-ish) — OWL is the Web Ontology Language (speaker's expansion as captioned); "Bohm and Jacopini" ([12:42](https://youtu.be/Sir59K8ZDPU?t=762)) = Böhm–Jacopini; "coil@burkly" = an email address, not reproduced. Historical claims are his. **Coverage:** all 520 available caption segments (0:01–21:17) read; caption-free stretches ≥10 s: 0:01–0:12 and 20:59–21:15 (after applause, captions show "[music]"; audio not checked); code and table slides not seen.

## TL;DR
- Framing: CS degrees no longer guarantee jobs, yet "5,000 people are here" ([0:41](https://youtu.be/Sir59K8ZDPU?t=41)). Philosophy from "Sister Corita Kent" ([1:10](https://youtu.be/Sir59K8ZDPU?t=70)), popularized by John Cage: "no fail. There's only make" ([1:26](https://youtu.be/Sir59K8ZDPU?t=86)); write by hand — "Just don't type" ([2:00](https://youtu.be/Sir59K8ZDPU?t=120)).
- Two lineages: agents (McCarthy, Selfridge, "Marvin Minsky, Society of Mind", [2:40](https://youtu.be/Sir59K8ZDPU?t=160); AI term "1956", [2:54](https://youtu.be/Sir59K8ZDPU?t=174)) — perceive, decide, act; ontologies from "Aristotle" ([3:13](https://youtu.be/Sir59K8ZDPU?t=193)) to Quine and "Gruber, 1993" ([3:39](https://youtu.be/Sir59K8ZDPU?t=219)): "a formal specification of a shared conceptualization" ([3:54](https://youtu.be/Sir59K8ZDPU?t=234)).
- "neuro-symbolic" AI ([4:26](https://youtu.be/Sir59K8ZDPU?t=266)) keeps probabilistic LLMs on guardrails; hallucination is "the feature" ([5:05](https://youtu.be/Sir59K8ZDPU?t=305)).
- Ontologies = entities, relationships, properties; graphs beat rigid "relational" tables ([5:45](https://youtu.be/Sir59K8ZDPU?t=345)). Build "top-down" with experts ([6:22](https://youtu.be/Sir59K8ZDPU?t=382)) — like '80s "expert systems" ([6:49](https://youtu.be/Sir59K8ZDPU?t=409)) that didn't scale → "AI winter" ([7:21](https://youtu.be/Sir59K8ZDPU?t=441)) — or "bottom up" from data ([7:55](https://youtu.be/Sir59K8ZDPU?t=475)). Reuse "schema.org" ([8:23](https://youtu.be/Sir59K8ZDPU?t=503)), "FOAF" ([8:33](https://youtu.be/Sir59K8ZDPU?t=513)), "Dublin Core" ([8:40](https://youtu.be/Sir59K8ZDPU?t=520)), "DBpedia" ([8:54](https://youtu.be/Sir59K8ZDPU?t=534)).
- Inference/constraints beside the graph: "RDFS" ([9:31](https://youtu.be/Sir59K8ZDPU?t=571)) domain/range ("Bob teaches Scooter" ⇒ Bob is a teacher/person, Scooter a student, [10:14](https://youtu.be/Sir59K8ZDPU?t=614)–[10:26](https://youtu.be/Sir59K8ZDPU?t=626)); OWL "transitive" (ancestor, [10:50](https://youtu.be/Sir59K8ZDPU?t=650)); "functional property" (one father ⇒ two names are the same individual, [11:31](https://youtu.be/Sir59K8ZDPU?t=691)–[11:59](https://youtu.be/Sir59K8ZDPU?t=719)).
- Loops: "Bohm and Jacopini in 1966" ([12:42](https://youtu.be/Sir59K8ZDPU?t=762)) — sequence, conditional, loop ⇒ "Turing" complete ([13:05](https://youtu.be/Sir59K8ZDPU?t=785)); agents add loops, which can break, "drift" ([13:51](https://youtu.be/Sir59K8ZDPU?t=831)), and "cost you money" ([14:00](https://youtu.be/Sir59K8ZDPU?t=840)).
- Code (Claude agent loop): "while true" ([14:39](https://youtu.be/Sir59K8ZDPU?t=879)); LLM proposes tool call; check "stop reason" ([16:08](https://youtu.be/Sir59K8ZDPU?t=968)); after tool runs, a "validator" using ontologies ([17:04](https://youtu.be/Sir59K8ZDPU?t=1024)) judges reasonableness; else retry or human. "Pydantic at the door, ontology at the ledger" ([18:23](https://youtu.be/Sir59K8ZDPU?t=1103)); agents ideally free of "side effects" ([18:30](https://youtu.be/Sir59K8ZDPU?t=1110)) until validated.
- OWL catches: a "second refund" on the same order ([19:11](https://youtu.be/Sir59K8ZDPU?t=1151)); payout to support rep vs buyer via "disjoint" classes ([19:27](https://youtu.be/Sir59K8ZDPU?t=1167)); made-up status "probably shipped" ([19:38](https://youtu.be/Sir59K8ZDPU?t=1178)) vs allowed enum. A reasoner keeps the LLM on track — "keep it honest" ([20:16](https://youtu.be/Sir59K8ZDPU?t=1216)). Site: "codesupreme.ai" ([20:42](https://youtu.be/Sir59K8ZDPU?t=1242)).

## Architecture
```mermaid
flowchart LR
  LLM[LLM proposes tool call] --> PY[Pydantic type check at the door]
  PY --> TOOL[Tool runs]
  TOOL --> VAL[Ontology reasoner, RDFS and OWL constraints]
  VAL -->|valid| COMMIT[Commit side effects]
  VAL -->|invalid| LLM
  VAL -->|unclear| HUM[Human in the loop]
```

## Evidence
- Conceptual with toy examples; no benchmarks.

## Lessons
- Layer typed schemas and ontology constraints around agent tool results before side effects.

## Quotes
- "a formal specification of a shared conceptualization" ([3:54](https://youtu.be/Sir59K8ZDPU?t=234))
- "Pydantic at the door, ontology at the ledger" ([18:23](https://youtu.be/Sir59K8ZDPU?t=1103))

## Q&A
None.

## Our analysis: layered context for Mahdi
- Librarian lens: this is home turf — Dublin Core, controlled vocabularies, authority files. A librarian's ontology skills map directly onto agent guardrails; strong personal-brand angle.
- Reliable AI: symbolic validation is deterministic, auditable verification.

## Key concepts
[[Ontologies]] · [[Knowledge graphs]] · [[Neuro-symbolic AI]] · [[RDFS]] · [[OWL]] · [[Dublin Core]] · [[Schema validation]] · [[Agent guardrails]]

## Open questions
- Maintenance cost of ontologies vs. the scaling failures of expert systems he cites?

## References
- Talk: https://www.youtube.com/watch?v=Sir59K8ZDPU
