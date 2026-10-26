# Chapter 10: Agentic coding and spec-driven development
#chapter #part-iv #intermediate

Part IV: AI-assisted software engineering · Level: Intermediate · Pillars: Business-first AI; Leading an AI team · Status: **done**

## Overview
Using agents to understand and modernize existing code, and writing specs as the main input to AI coding.

## Prerequisites
- [[book/chapters/01-what-agents-are|Ch1: What AI agents are (and are not)]]
- [[book/chapters/05-frameworks-and-loops|Ch5: Frameworks, workflows and loops]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 10.1 Agentic coding for modernization | [[../../notes/agentic-coding|What Is Agentic Coding? How AI Agents Modernize Code]] ([video](https://www.youtube.com/watch?v=PjrXaC5UsIw)) | IBM Technology | 10:20 | done |
| 10.2 Spec-driven development | [[../../notes/spec-driven-development|Spec-Driven Development: AI Assisted Coding Explained]] ([video](https://www.youtube.com/watch?v=mViFYTwWvcM)) | IBM Technology | 8:59 | done |

## Key concepts
_From the chapter notes._
- Agents for code understanding
- Legacy modernization
- Spec first, code second
- **Lost understanding is the real legacy problem** (the iceberg below the visible code)
- **Three hard parts:** tangled dependencies, framework gaps, undocumented external connections
- **Cycle:** analyze → find safe boundaries → generate tests → human review → run old and new in parallel → expand
- **Vibe coding:** prompt → code → re-prompt until it looks right. Fast, but non-deterministic and hard to explain
- **SDD:** prompt for behavior and constraints → requirements → design + to-dos → implement → test
- **Approval gates** before any code is written; editing a spec is cheap

## Related research
- [[research/agentic-coding]]
- [[research/spec-driven-development]]

## Posts available
- [[posts/agentic-coding]] (LinkedIn, X single, X thread)
- [[posts/spec-driven-development]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/11-ai-ready-codebases|Ch11: AI-ready codebases]]

Up: [[book/outline]] · Path: [[study-path]]
