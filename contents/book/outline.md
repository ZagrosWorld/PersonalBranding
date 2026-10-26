# Book outline
#index #book

Twelve chapters in four parts, built from 24 unique source videos (the duplicate `hat Is Agentic Coding...` file is skipped). Each video has one home chapter. Status: **done** = note, research and posts exist; **pending** = source only.

Study order: [[study-path]]. Update rules: [[MAINTENANCE]].

```mermaid
mindmap
  root((AI in production))
    Part I: Foundations
      Ch1 What AI agents are and are not
      Ch2 Giving models knowledge - RAG, CAG and the web
    Part II: Building agents
      Ch3 Context engineering and memory
      Ch4 Agent skills
      Ch5 Frameworks, workflows and loops
    Part III: Agents in production
      Ch6 Multi-agent systems and scaling
      Ch7 Evals and reliability
      Ch8 Secure agent architecture
      Ch9 Trusting AI decisions - decision models
    Part IV: AI-assisted software engineering
      Ch10 Agentic coding and spec-driven development
      Ch11 AI-ready codebases
      Ch12 End-to-end AI coding workflow
```

## Part I: Foundations
_What agents are and where model knowledge comes from_

### Chapter 1: [[book/chapters/01-what-agents-are|What AI agents are (and are not)]]
The vocabulary: model vs agent vs agentic system, tools in a loop, and common myths about what LLMs can do.
- Pillars: Demo vs production; Business-first AI
- Level: Fundamentals
- Status: **done**
- Sections:
  - 1.1 Agents and agentic AI: [[notes/power-of-ai-agents|The Power of AI Agents and Agentic AI Explained]] ([video](https://www.youtube.com/watch?v=2j26a5dmCnI)) · 10:24 · done
  - 1.2 Myths vs reality: [[notes/five-ai-myths|5 AI Myths & The Truth Behind Them: ML, Context, Agents & More]] ([video](https://www.youtube.com/watch?v=OWPRU_Pc4Ng)) · 14:31 · done

### Chapter 2: [[book/chapters/02-giving-models-knowledge|Giving models knowledge: RAG, CAG and the web]]
Why models have knowledge gaps and the main ways to fill them: retrieval, cache-augmented generation, and live web access.
- Pillars: Business-first AI; Demo vs production
- Level: Fundamentals
- Status: **done**
- Sections:
  - 2.1 RAG vs CAG: [[notes/rag-vs-cag|RAG vs. CAG: Solving Knowledge Gaps in AI Models]] ([video](https://www.youtube.com/watch?v=HdafI0t3sEY)) · 15:59 · done
  - 2.2 How RAG evolved toward agentic retrieval: [[notes/rags-evolution|RAG's Evolution: From Simple Retrieval to Agentic AI]] ([video](https://www.youtube.com/watch?v=JB2P5Gk23VI)) · 8:48 · done
  - 2.3 Web access for models: [[notes/why-ai-needs-web-access|Why Does AI Need Access to the Web?]] ([video](https://www.youtube.com/watch?v=IRtSdLX_Obw)) · 19:03 · done
- See also: [[book/chapters/03-context-and-memory|Ch3]]

## Part II: Building agents
_Context, memory, skills and the frameworks that run them_

### Chapter 3: [[book/chapters/03-context-and-memory|Context engineering and memory]]
What goes into the context window, how it fails, and the different kinds of memory an agent can use.
- Pillars: Evals and reliability; Demo vs production
- Level: Intermediate
- Status: **done**
- Sections:
  - 3.1 Context failure modes: [[notes/context-engineering-failure-modes|Context Engineering for AI Agents: 4 Failure Modes to Avoid]] ([video](https://www.youtube.com/watch?v=BwXremQ-i6I)) · 10:20 · done
  - 3.2 Skills vs MCP vs RAG vs memory: [[notes/skills-vs-mcp-vs-rag-vs-memory|Skills vs MCP vs RAG vs Memory: What AI Agents Need to Know]] ([video](https://www.youtube.com/watch?v=X4FVEEegCbk)) · 9:10 · done
  - 3.3 Four types of agent memory: [[notes/four-types-of-agent-memory|The Four Types of Memory Every AI Agent Needs]] ([video](https://www.youtube.com/watch?v=BacJ6sEhqMo)) · 10:40 · done
- See also: [[book/chapters/04-agent-skills|Ch4]]

### Chapter 4: [[book/chapters/04-agent-skills|Agent skills]]
Packaging know-how as skills an agent loads when needed, and the common mistakes when writing them.
- Pillars: Demo vs production
- Level: Intermediate
- Status: **done**
- Sections:
  - 4.1 Five best practices for skills: [[notes/agent-skills-best-practices|5 Best Practices for Building AI Agent Skills]] ([video](https://www.youtube.com/watch?v=qYNs80FKIVc)) · ~13:08 · done
- See also: [[book/chapters/12-end-to-end-ai-coding-workflow|Ch12]]

### Chapter 5: [[book/chapters/05-frameworks-and-loops|Frameworks, workflows and loops]]
How agent code is structured: chains vs graphs, workflow vs agent patterns, and loop engineering as the step after prompt engineering.
- Pillars: Demo vs production; Leading an AI team
- Level: Intermediate
- Status: **done**
- Sections:
  - 5.1 LangChain vs LangGraph: [[notes/langchain-vs-langgraph|LangChain vs LangGraph: A Tale of Two Frameworks]] ([video](https://www.youtube.com/watch?v=qAF1NjEVHhY)) · 9:54 · done
  - 5.2 Agentic frameworks and patterns: [[notes/agentic-ai-frameworks|Agentic AI Frameworks Explained: Workflows, Multi-Agent, & Production]] ([video](https://www.youtube.com/watch?v=ZVPlLaehjLk)) · 11:53 · done
  - 5.3 Loop engineering: [[notes/loop-engineering|What Is Loop Engineering? Building Better AI Agents]] ([video](https://www.youtube.com/watch?v=DQBqh6gcx7U)) · 10:48 · done
- See also: [[book/chapters/06-multi-agent-and-scale|Ch6]]

## Part III: Agents in production
_Scale, evals, security and trust_

### Chapter 6: [[book/chapters/06-multi-agent-and-scale|Multi-agent systems and scaling]]
When one agent is not enough, why agents are easy to demo and hard to scale, and the 'agent OS' idea for state and coordination.
- Pillars: Demo vs production; Leading an AI team
- Level: Advanced
- Status: **done**
- Sections:
  - 6.1 Multi-agent systems: [[notes/multi-agent-systems|Multi AI Agent Systems: When One AI Brain Isn't Enough]] ([video](https://www.youtube.com/watch?v=kYkZI3oj2W4)) · 10:55 · done
  - 6.2 Scaling challenges: [[notes/scaling-agent-systems|Building AI Agent Systems and Scaling Challenges in Agentic AI]] ([video](https://www.youtube.com/watch?v=fCHe_fOqlYA)) · 13:05 · done
  - 6.3 An operating system for agents: [[notes/agent-operating-system|Why AI Agents Need an Operating System]] ([video](https://www.youtube.com/watch?v=IVGjBxqygmI)) · ~12:11 · done
- See also: [[book/chapters/07-evals-and-reliability|Ch7]]

### Chapter 7: [[book/chapters/07-evals-and-reliability|Evals and reliability]]
Why leaderboard scores do not predict production behavior, and how to test agents on your own tasks.
- Pillars: Evals and reliability
- Level: Advanced
- Status: **done**
- Sections:
  - 7.1 Benchmarks vs reality: [[notes/benchmarks-vs-reality|LLM & AI Agent Benchmarks vs Reality: Why AI Applications Break]] ([video](https://www.youtube.com/watch?v=nVImVgKpoOY)) · 15:01 · done
- See also: [[book/chapters/06-multi-agent-and-scale|Ch6]], [[book/chapters/09-trust-and-decision-models|Ch9]]

### Chapter 8: [[book/chapters/08-secure-agents|Secure agent architecture]]
Designing autonomous agents so tool access and actions stay safe.
- Pillars: Demo vs production; Leading an AI team
- Level: Advanced
- Status: **done**
- Sections:
  - 8.1 Architecting secure agents: [[notes/secure-agents|Guide to Architect Secure AI Agents: Best Practices for Safety]] ([video](https://www.youtube.com/watch?v=UMYtqHptYvA)) · 13:44 · done
- See also: [[book/chapters/07-evals-and-reliability|Ch7]]

### Chapter 9: [[book/chapters/09-trust-and-decision-models|Trusting AI decisions: decision models]]
A model type that picks from a list and gives a probability per answer instead of generating text, and what that means for trust.
- Pillars: Evals and reliability; Business-first AI
- Level: Advanced
- Status: **done**
- Sections:
  - 9.1 What Jev is: [[notes/what-is-jev|What Is Jev? The AI Model That Doesn't Generate Text]] ([video](https://www.youtube.com/watch?v=YGgNBcIgI4s)) · 15:03 · done
  - 9.2 Can you trust its decisions: [[notes/problem-with-jev|The Problem with Jev: Can You Trust AI Decisions?]] ([video](https://www.youtube.com/watch?v=_yO_Q7qo0HQ)) · ~12:53 · done
- See also: [[book/chapters/07-evals-and-reliability|Ch7]]

## Part IV: AI-assisted software engineering
_Using agents to write and maintain code_

### Chapter 10: [[book/chapters/10-agentic-coding-and-specs|Agentic coding and spec-driven development]]
Using agents to understand and modernize existing code, and writing specs as the main input to AI coding.
- Pillars: Business-first AI; Leading an AI team
- Level: Intermediate
- Status: **done**
- Sections:
  - 10.1 Agentic coding for modernization: [[notes/agentic-coding|What Is Agentic Coding? How AI Agents Modernize Code]] ([video](https://www.youtube.com/watch?v=PjrXaC5UsIw)) · 10:20 · done
  - 10.2 Spec-driven development: [[notes/spec-driven-development|Spec-Driven Development: AI Assisted Coding Explained]] ([video](https://www.youtube.com/watch?v=mViFYTwWvcM)) · 8:59 · done
- See also: [[book/chapters/11-ai-ready-codebases|Ch11]]

### Chapter 11: [[book/chapters/11-ai-ready-codebases|AI-ready codebases]]
The constraints AI puts on a codebase and how to clean up code that AI has already degraded.
- Pillars: Demo vs production; Leading an AI team
- Level: Advanced
- Status: **done**
- Sections:
  - 11.1 Making a codebase ready for AI: [[notes/codebase-not-ready-for-ai|Your codebase is NOT ready for AI (here's how to fix it)]] ([video](https://www.youtube.com/watch?v=uC44zFz7JSM)) · 8:50 · done
  - 11.2 De-slopping a codebase: [[notes/deslop-a-codebase|How To De-Slop A Codebase Ruined By AI (with one skill)]] ([video](https://www.youtube.com/watch?v=3MP8D-mdheA)) · ~11:14 · done
- See also: [[book/chapters/04-agent-skills|Ch4]]

### Chapter 12: [[book/chapters/12-end-to-end-ai-coding-workflow|End-to-end AI coding workflow]]
A full workflow from idea to shipped code built on a public skills repo. Capstone of Part IV.
- Pillars: Leading an AI team
- Level: Advanced
- Status: **done**
- Sections:
  - 12.1 mattpocock/skills walkthrough: [[notes/mattpocock-skills-workflow|mattpocock/skills: A complete AI Coding workflow, end-to-end]] ([video](https://www.youtube.com/watch?v=M6mYodf0dJM)) · 17:17 · done
- See also: [[book/chapters/04-agent-skills|Ch4]]

Back to [[README]]
