# Study path: fundamentals to advanced
#index #study-path

Read the chapters in this order. Each video lists its length. Lengths come from the YouTube page; `~` means estimated from the last transcript timestamp.

```mermaid
flowchart LR
  subgraph Fundamentals
    C1["Ch1 What AI agents are and are not"]
    C2["Ch2 Giving models knowledge - RAG, CAG and the web"]
  end
  subgraph Intermediate
    C3["Ch3 Context engineering and memory"]
    C4["Ch4 Agent skills"]
    C5["Ch5 Frameworks, workflows and loops"]
    C10["Ch10 Agentic coding and spec-driven development"]
  end
  subgraph Advanced
    C7["Ch7 Evals and reliability"]
    C6["Ch6 Multi-agent systems and scaling"]
    C8["Ch8 Secure agent architecture"]
    C9["Ch9 Trusting AI decisions - decision models"]
    C11["Ch11 AI-ready codebases"]
    C12["Ch12 End-to-end AI coding workflow"]
  end
  C1 --> C2
  C1 --> C3
  C2 --> C3
  C3 --> C4
  C1 --> C5
  C3 --> C5
  C3 --> C6
  C5 --> C6
  C1 --> C7
  C3 --> C7
  C5 --> C8
  C6 --> C8
  C7 --> C9
  C1 --> C10
  C5 --> C10
  C10 --> C11
  C4 --> C12
  C10 --> C12
  C11 --> C12
```

## Stage 1: Fundamentals (about 69 min)
**Why here:** Every later chapter assumes you know what an agent is and how a model gets knowledge it was not trained on.

### [[book/chapters/01-what-agents-are|Ch1: What AI agents are (and are not)]]
1. [[notes/power-of-ai-agents|The Power of AI Agents and Agentic AI Explained]] ([video](https://www.youtube.com/watch?v=2j26a5dmCnI)) · 10:24
2. [[notes/five-ai-myths|5 AI Myths & The Truth Behind Them: ML, Context, Agents & More]] ([video](https://www.youtube.com/watch?v=OWPRU_Pc4Ng)) · 14:31

### [[book/chapters/02-giving-models-knowledge|Ch2: Giving models knowledge: RAG, CAG and the web]]
3. [[notes/rag-vs-cag|RAG vs. CAG: Solving Knowledge Gaps in AI Models]] ([video](https://www.youtube.com/watch?v=HdafI0t3sEY)) · 15:59
4. [[notes/rags-evolution|RAG's Evolution: From Simple Retrieval to Agentic AI]] ([video](https://www.youtube.com/watch?v=JB2P5Gk23VI)) · 8:48
5. [[notes/why-ai-needs-web-access|Why Does AI Need Access to the Web?]] ([video](https://www.youtube.com/watch?v=IRtSdLX_Obw)) · 19:03

**Checkpoint:** Can you explain, in two sentences to a manager, the difference between a chatbot and an agent, and when you would pick RAG over CAG?

## Stage 2: Intermediate (about 95 min)
**Why here:** Context, memory and skills are the inputs an agent works with; frameworks and loops are how it runs. Agentic coding (Ch10) only needs Part I plus loops, so it fits here.

### [[book/chapters/03-context-and-memory|Ch3: Context engineering and memory]]
6. [[notes/context-engineering-failure-modes|Context Engineering for AI Agents: 4 Failure Modes to Avoid]] ([video](https://www.youtube.com/watch?v=BwXremQ-i6I)) · 10:20
7. [[notes/skills-vs-mcp-vs-rag-vs-memory|Skills vs MCP vs RAG vs Memory: What AI Agents Need to Know]] ([video](https://www.youtube.com/watch?v=X4FVEEegCbk)) · 9:10
8. [[notes/four-types-of-agent-memory|The Four Types of Memory Every AI Agent Needs]] ([video](https://www.youtube.com/watch?v=BacJ6sEhqMo)) · 10:40

### [[book/chapters/04-agent-skills|Ch4: Agent skills]]
9. [[notes/agent-skills-best-practices|5 Best Practices for Building AI Agent Skills]] ([video](https://www.youtube.com/watch?v=qYNs80FKIVc)) · ~13:08

### [[book/chapters/05-frameworks-and-loops|Ch5: Frameworks, workflows and loops]]
10. [[notes/langchain-vs-langgraph|LangChain vs LangGraph: A Tale of Two Frameworks]] ([video](https://www.youtube.com/watch?v=qAF1NjEVHhY)) · 9:54
11. [[notes/agentic-ai-frameworks|Agentic AI Frameworks Explained: Workflows, Multi-Agent, & Production]] ([video](https://www.youtube.com/watch?v=ZVPlLaehjLk)) · 11:53
12. [[notes/loop-engineering|What Is Loop Engineering? Building Better AI Agents]] ([video](https://www.youtube.com/watch?v=DQBqh6gcx7U)) · 10:48

### [[book/chapters/10-agentic-coding-and-specs|Ch10: Agentic coding and spec-driven development]]
13. [[notes/agentic-coding|What Is Agentic Coding? How AI Agents Modernize Code]] ([video](https://www.youtube.com/watch?v=PjrXaC5UsIw)) · 10:20
14. [[notes/spec-driven-development|Spec-Driven Development: AI Assisted Coding Explained]] ([video](https://www.youtube.com/watch?v=mViFYTwWvcM)) · 8:59

**Checkpoint:** Given an agent that gets worse as a task gets longer, which context failure would you suspect first, and would you fix it with a skill, memory, RAG or a different loop design?

## Stage 3: Advanced (about 130 min)
**Why here:** Evals come first in this stage because scaling, security and trust decisions all need a way to measure. Multi-agent and security need frameworks (Ch5). Codebase work (Ch11, Ch12) builds on Ch10 and skills (Ch4).

### [[book/chapters/07-evals-and-reliability|Ch7: Evals and reliability]]
15. [[notes/benchmarks-vs-reality|LLM & AI Agent Benchmarks vs Reality: Why AI Applications Break]] ([video](https://www.youtube.com/watch?v=nVImVgKpoOY)) · 15:01

### [[book/chapters/06-multi-agent-and-scale|Ch6: Multi-agent systems and scaling]]
16. [[notes/multi-agent-systems|Multi AI Agent Systems: When One AI Brain Isn't Enough]] ([video](https://www.youtube.com/watch?v=kYkZI3oj2W4)) · 10:55
17. [[notes/scaling-agent-systems|Building AI Agent Systems and Scaling Challenges in Agentic AI]] ([video](https://www.youtube.com/watch?v=fCHe_fOqlYA)) · 13:05
18. [[notes/agent-operating-system|Why AI Agents Need an Operating System]] ([video](https://www.youtube.com/watch?v=IVGjBxqygmI)) · ~12:11

### [[book/chapters/08-secure-agents|Ch8: Secure agent architecture]]
19. [[notes/secure-agents|Guide to Architect Secure AI Agents: Best Practices for Safety]] ([video](https://www.youtube.com/watch?v=UMYtqHptYvA)) · 13:44

### [[book/chapters/09-trust-and-decision-models|Ch9: Trusting AI decisions: decision models]]
20. [[notes/what-is-jev|What Is Jev? The AI Model That Doesn't Generate Text]] ([video](https://www.youtube.com/watch?v=YGgNBcIgI4s)) · 15:03
21. [[notes/problem-with-jev|The Problem with Jev: Can You Trust AI Decisions?]] ([video](https://www.youtube.com/watch?v=_yO_Q7qo0HQ)) · ~12:53

### [[book/chapters/11-ai-ready-codebases|Ch11: AI-ready codebases]]
22. [[notes/codebase-not-ready-for-ai|Your codebase is NOT ready for AI (here's how to fix it)]] ([video](https://www.youtube.com/watch?v=uC44zFz7JSM)) · 8:50
23. [[notes/deslop-a-codebase|How To De-Slop A Codebase Ruined By AI (with one skill)]] ([video](https://www.youtube.com/watch?v=3MP8D-mdheA)) · ~11:14

### [[book/chapters/12-end-to-end-ai-coding-workflow|Ch12: End-to-end AI coding workflow]]
24. [[notes/mattpocock-skills-workflow|mattpocock/skills: A complete AI Coding workflow, end-to-end]] ([video](https://www.youtube.com/watch?v=M6mYodf0dJM)) · 17:17

**Checkpoint:** How would you prove to a business owner that a multi-agent system is safe and reliable enough to ship, with evals on their tasks, not a leaderboard?

Total: 24 videos, about 4 h 54 min of watching.

Up: [[book/outline]] · [[README]]
