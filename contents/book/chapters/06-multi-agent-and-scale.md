# Chapter 6: Multi-agent systems and scaling
#chapter #part-iii #advanced

Part III: Agents in production · Level: Advanced · Pillars: Demo vs production; Leading an AI team · Status: **done**

## Overview
When one agent is not enough, why agents are easy to demo and hard to scale, and the 'agent OS' idea for state and coordination.

## Prerequisites
- [[book/chapters/03-context-and-memory|Ch3: Context engineering and memory]]
- [[book/chapters/05-frameworks-and-loops|Ch5: Frameworks, workflows and loops]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 6.1 Multi-agent systems | [[../../notes/multi-agent-systems|Multi AI Agent Systems: When One AI Brain Isn't Enough]] ([video](https://www.youtube.com/watch?v=kYkZI3oj2W4)) | IBM Technology | 10:55 | done |
| 6.2 Scaling challenges | [[../../notes/scaling-agent-systems|Building AI Agent Systems and Scaling Challenges in Agentic AI]] ([video](https://www.youtube.com/watch?v=fCHe_fOqlYA)) | IBM Technology | 13:05 | done |
| 6.3 An operating system for agents | [[../../notes/agent-operating-system|Why AI Agents Need an Operating System]] ([video](https://www.youtube.com/watch?v=IVGjBxqygmI)) | IBM Technology | ~12:11 | done |

## Key concepts
_From the chapter notes._
- Orchestrator and specialist agents
- Cross-checking agents
- Scaling limits
- Shared state and memory across runs
- **Single agents hallucinate confidence:** same conviction for wrong and right answers
- **Institutional precedent:** second opinions, tumor boards, four-eyes principle, co-pilots and checklists
- **Mission Control pattern:** specialists, go/no-go poll, one no-go pauses everything
- **Two meanings of scale:** more requests vs more capability. The second changes everything
- **Cost per decision** and cost per successful outcome rise non-linearly with scope
- **Failures propagate** across time and into memory (Washington DC vs State)
- **Three layers:** agents → agent OS kernel → infrastructure
- **Scheduler:** prioritize live, user-facing work over background jobs
- **Memory manager:** short-term, long-term, episodic

## Related research
- [[research/multi-agent-systems]]
- [[research/scaling-agent-systems]]
- [[research/agent-operating-system]]

## Posts available
- [[posts/multi-agent-systems]] (LinkedIn, X single, X thread)
- [[posts/scaling-agent-systems]] (LinkedIn, X single, X thread)
- [[posts/agent-operating-system]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/07-evals-and-reliability|Ch7: Evals and reliability]]

Up: [[book/outline]] · Path: [[study-path]]
