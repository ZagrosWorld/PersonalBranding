---
title: "Spec-Driven Testing for Agents With A Brain the Size of A Planet"
speaker: ["Steven Willmott"]
company: SafeIntelligence
date: 2026-05-31
url: https://www.youtube.com/watch?v=UQKg0td-Bf4
batch: "Browser Agents & Agent-Ready Web"
format: talk (~12.5 min, solo, slides; conference session, no live demo)
tags: [spec-driven-testing, agent-evaluation, robustness, red-teaming, agent-cards, a2a, ml-validation]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Browser Agents & Agent-Ready Web]]

# Spec-Driven Testing for Agents With A Brain the Size of A Planet — Steven Willmott (SafeIntelligence)

He introduces himself as "Steve", CEO of Safe Intelligence, a company "around for 3 years" ([0:17](https://youtu.be/UQKg0td-Bf4?t=17)–[0:19](https://youtu.be/UQKg0td-Bf4?t=19)). The full name is from the metadata. His prior company did API infrastructure, and he says he helped write the OpenAPI spec ([12:06](https://youtu.be/UQKg0td-Bf4?t=726)–[12:10](https://youtu.be/UQKg0td-Bf4?t=730)).

Coverage: all 407 caption segments, 0:07–12:45, read end to end. No source gaps. He refers to slides (an agent-card skill example, a product-support example) whose content isn't in the captions. He also references a previous talk by "Phil" from Braintrust (captioned "Brain Trust", [1:24](https://youtu.be/UQKg0td-Bf4?t=84)).

## TL;DR
- **Company context** ([0:26](https://youtu.be/UQKg0td-Bf4?t=26)–[1:00](https://youtu.be/UQKg0td-Bf4?t=60)): they use formal verification on vision and tabular models, checking whole regions of input space for perturbation flips. "Yesterday" ([0:49](https://youtu.be/UQKg0td-Bf4?t=49)) they released an analogous product for LLMs, which generates edge and test cases because they don't have the model itself.
- **The premise to challenge** ([2:15](https://youtu.be/UQKg0td-Bf4?t=135)): "a smarter agent is a better agent"? It's not always true (Marvin, the depressed robot from Hitchhiker's Guide, [2:36](https://youtu.be/UQKg0td-Bf4?t=156)).
  - Some jailbreaks work *better* on large models: a bad instruction hidden in a poem is lost on a small model but executed by a large one ([3:01](https://youtu.be/UQKg0td-Bf4?t=181)–[3:20](https://youtu.be/UQKg0td-Bf4?t=200)).
  - A broad remit means more surface area to exploit and to test ([3:29](https://youtu.be/UQKg0td-Bf4?t=209)–[3:33](https://youtu.be/UQKg0td-Bf4?t=213)).
  - Cost and latency.
  - So you want an agent "good enough to perform" but not capable of arbitrary harm, judged on two axes: what instructions it accepts, and what tools it can use (e.g. wiring "millions of dollars", [4:30](https://youtu.be/UQKg0td-Bf4?t=270)).
- **Spec-driven validation / testing** ([5:03](https://youtu.be/UQKg0td-Bf4?t=303)–[5:05](https://youtu.be/UQKg0td-Bf4?t=305)) means specifying the role or task benchmark independently of the agent. A spec has these components:
  1. Datasets (ground truth).
  2. **Rules**, e.g. no discount over 10%, no refunds past 30 days ([5:35](https://youtu.be/UQKg0td-Bf4?t=335)–[5:40](https://youtu.be/UQKg0td-Bf4?t=340)). Proving that a rule is never violated is hard.
  3. **Ontologies and dictionaries**, e.g. an airline only flies to certain destinations ([5:58](https://youtu.be/UQKg0td-Bf4?t=358)), and internal terminology.
  4. **Domain knowledge** on which terms are substitutable (gross profit ≠ gross sales, [6:44](https://youtu.be/UQKg0td-Bf4?t=404)).
  5. **Rights and roles**: logged in or out, permissions ([6:59](https://youtu.be/UQKg0td-Bf4?t=419)).
  6. **Robustness requirements** ([7:08](https://youtu.be/UQKg0td-Bf4?t=428)): vision analogues (detecting a runway in fog or with camera shake, [7:25](https://youtu.be/UQKg0td-Bf4?t=445)), and for agents, typos, rephrasing and stability ([7:32](https://youtu.be/UQKg0td-Bf4?t=452)–[7:40](https://youtu.be/UQKg0td-Bf4?t=460)).
- Go beyond treating the eval as just the test set. Use the A2A **agent card** ([8:18](https://youtu.be/UQKg0td-Bf4?t=498)). These are effectively integration tests ([8:40](https://youtu.be/UQKg0td-Bf4?t=520)), and you should make the implicit explicit.
- **Uses of the spec** in their platform ([8:52](https://youtu.be/UQKg0td-Bf4?t=532)–[9:40](https://youtu.be/UQKg0td-Bf4?t=580)):
  - **Security checks**: an agent is most vulnerable in the domains it is supposed to act in, where it has the most power.
  - **Robustness**: vary inputs within the spec envelope.
  - "my point here is not to shill the product" ([9:41](https://youtu.be/UQKg0td-Bf4?t=581)).
- **Close** ([11:01](https://youtu.be/UQKg0td-Bf4?t=661)–[12:30](https://youtu.be/UQKg0td-Bf4?t=750)):
  - Specify behaviour, and stay "independent of the implementation" (LangSmith, Vertex), keeping integration, unit and penetration tests portable ([11:14](https://youtu.be/UQKg0td-Bf4?t=674)).
  - Close the loop: "backyard type of RL", which isn't proper RL on the model ([11:46](https://youtu.be/UQKg0td-Bf4?t=706)).
  - Express specs in a GitHub repo and "version the hell" out of them ([12:23](https://youtu.be/UQKg0td-Bf4?t=743)).

## Architecture
```mermaid
flowchart LR
  SPEC[Agent spec in repo: data, rules, ontology, domain terms, roles, robustness envelope] --> SEC[Security tests in agent's own domains]
  SPEC --> ROB[Robustness variants: typos, rephrasing]
  SPEC --> INT[Integration and unit tests]
  SEC --> RUN[Run agent automatically]
  ROB --> RUN
  INT --> RUN
  RUN --> RES[Results and gaps]
  RES --> FIX[Iterate agent outside model]
  FIX --> RUN
```

## Evidence
These are conceptual claims with no numbers or results shown. The poem-jailbreak point is stated as an observation, without a citation.

## Lessons
- An eval set isn't a spec. Rules, ontologies, roles and robustness envelopes need to be explicit.
- Target security testing at the agent's own domain.
- Keep specs portable across agent frameworks.

## Quotes
- "a smarter agent is a better agent, right?" ([2:15](https://youtu.be/UQKg0td-Bf4?t=135))
- "Stay independent of the implementation" ([11:14](https://youtu.be/UQKg0td-Bf4?t=674))

## Q&A
None in the recording. It ends with a booth plug (ducks reading "think harder" [1:12](https://youtu.be/UQKg0td-Bf4?t=72), a LEGO-prize game [12:35](https://youtu.be/UQKg0td-Bf4?t=755)).

## Our analysis: layered context for Mahdi
- **Beginner:** write down what the agent must never do and what words mean in your business, then test against that list.
- **Practitioner:** use the spec like an OpenAPI for behaviour (the author's lineage makes the analogy natural): versioned, tool-independent, and the source for generated tests.
- **Reliable AI:** smarter-is-not-safer is a strong, quotable thesis for the brand. Pair it with the capability-limiting argument.
- **Librarian lens:** ontologies and dictionaries as test inputs is cataloguing applied to QA.
- **Caveat:** this is a vendor talk.

## Key concepts
[[Spec-driven testing]] · [[Agent cards]] · [[Robustness testing]] · [[Red teaming]] · [[Agent evaluation]]

## Open questions
- What format would a portable behaviour spec take? He invites collaboration but gives no format.

## References
- Talk: https://www.youtube.com/watch?v=UQKg0td-Bf4
- A2A agent card specification (named)
