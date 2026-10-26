# Chapter 3: Context engineering and memory
#chapter #part-ii #intermediate

Part II: Building agents · Level: Intermediate · Pillars: Evals and reliability; Demo vs production · Status: **done**

## Overview
What goes into the context window, how it fails, and the different kinds of memory an agent can use.

## Prerequisites
- [[book/chapters/01-what-agents-are|Ch1: What AI agents are (and are not)]]
- [[book/chapters/02-giving-models-knowledge|Ch2: Giving models knowledge: RAG, CAG and the web]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 3.1 Context failure modes | [[../../notes/context-engineering-failure-modes|Context Engineering for AI Agents: 4 Failure Modes to Avoid]] ([video](https://www.youtube.com/watch?v=BwXremQ-i6I)) | IBM Technology | 10:20 | done |
| 3.2 Skills vs MCP vs RAG vs memory | [[../../notes/skills-vs-mcp-vs-rag-vs-memory|Skills vs MCP vs RAG vs Memory: What AI Agents Need to Know]] ([video](https://www.youtube.com/watch?v=X4FVEEegCbk)) | IBM Technology | 9:10 | done |
| 3.3 Four types of agent memory | [[../../notes/four-types-of-agent-memory|The Four Types of Memory Every AI Agent Needs]] ([video](https://www.youtube.com/watch?v=BacJ6sEhqMo)) | IBM Technology | 10:40 | done |

## Key concepts
_From the chapter notes._
- Context rot, poisoning, distraction, confusion
- Choosing skills, MCP, RAG or memory
- Short-term vs long-term memory types
- **Don't throw all context in:** the agent can get lost, hit dead ends or act generically
- **Skill = procedure + judgment,** loaded by progressive disclosure. Includes when to stop and escalate to a human
- **MCP = reach:** the agent is the MCP host; each system sits behind an MCP server that knows how to talk to it
- **Working memory:** the context window. Like RAM: fast, volatile, capped. Things in the middle get lost
- **Semantic memory:** facts, rules, conventions. In practice often a Markdown file (CLAUDE.md) loaded at session start
- **Procedural memory:** skills. The agent sees only name and description (roughly 100 tokens each) until a task needs the full skill

## Related research
- [[research/context-engineering-failure-modes]]
- [[research/skills-vs-mcp-vs-rag-vs-memory]]
- [[research/four-types-of-agent-memory]]

## Posts available
- [[posts/context-engineering-failure-modes]] (LinkedIn, X single, X thread)
- [[posts/skills-vs-mcp-vs-rag-vs-memory]] (LinkedIn, X single, X thread)
- [[posts/four-types-of-agent-memory]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/04-agent-skills|Ch4: Agent skills]]

Up: [[book/outline]] · Path: [[study-path]]
