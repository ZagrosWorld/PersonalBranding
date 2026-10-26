# Chapter 5: Frameworks, workflows and loops
#chapter #part-ii #intermediate

Part II: Building agents · Level: Intermediate · Pillars: Demo vs production; Leading an AI team · Status: **done**

## Overview
How agent code is structured: chains vs graphs, workflow vs agent patterns, and loop engineering as the step after prompt engineering.

## Prerequisites
- [[book/chapters/01-what-agents-are|Ch1: What AI agents are (and are not)]]
- [[book/chapters/03-context-and-memory|Ch3: Context engineering and memory]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 5.1 LangChain vs LangGraph | [[../../notes/langchain-vs-langgraph|LangChain vs LangGraph: A Tale of Two Frameworks]] ([video](https://www.youtube.com/watch?v=qAF1NjEVHhY)) | IBM Technology | 9:54 | done |
| 5.2 Agentic frameworks and patterns | [[../../notes/agentic-ai-frameworks|Agentic AI Frameworks Explained: Workflows, Multi-Agent, & Production]] ([video](https://www.youtube.com/watch?v=ZVPlLaehjLk)) | IBM Technology | 11:53 | done |
| 5.3 Loop engineering | [[../../notes/loop-engineering|What Is Loop Engineering? Building Better AI Agents]] ([video](https://www.youtube.com/watch?v=DQBqh6gcx7U)) | IBM Technology | 10:48 | done |

## Key concepts
_From the chapter notes._
- Chains vs state graphs
- Workflows vs autonomous agents
- Designing the agent loop instead of one perfect prompt
- **LangChain:** modular components chained in a fixed order. Good when you know the exact steps
- **Mix models per step:** the summarizer and the answerer can be different LLMs
- **LangGraph:** nodes, edges and shared state; a router node uses an LLM to pick the next action
- **Predictable → workflow** (customer support: search KB, reply, open ticket)
- **Exploratory → autonomous agents** (planner, coder, reviewer on open-ended problems)
- **Teamwork → role-based** (researcher, writer, editor with strict roles)
- **The loop:** goal → act → observe → adjust → back to goal
- **Verifiable goals with a stop condition,** or the agent loops forever or declares victory early
- **Triggers:** schedules (nightly cron) and hooks (file change, PR opened); hooks often enforce policy

## Related research
- [[research/langchain-vs-langgraph]]
- [[research/agentic-ai-frameworks]]
- [[research/loop-engineering]]

## Posts available
- [[posts/langchain-vs-langgraph]] (LinkedIn, X single, X thread)
- [[posts/agentic-ai-frameworks]] (LinkedIn, X single, X thread)
- [[posts/loop-engineering]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/06-multi-agent-and-scale|Ch6: Multi-agent systems and scaling]]

Up: [[book/outline]] · Path: [[study-path]]
