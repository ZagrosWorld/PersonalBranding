# Chapter 11: AI-ready codebases
#chapter #part-iv #advanced

Part IV: AI-assisted software engineering · Level: Advanced · Pillars: Demo vs production; Leading an AI team · Status: **done**

## Overview
The constraints AI puts on a codebase and how to clean up code that AI has already degraded.

## Prerequisites
- [[book/chapters/10-agentic-coding-and-specs|Ch10: Agentic coding and spec-driven development]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 11.1 Making a codebase ready for AI | [[../../notes/codebase-not-ready-for-ai|Your codebase is NOT ready for AI (here's how to fix it)]] ([video](https://www.youtube.com/watch?v=uC44zFz7JSM)) | Matt Pocock | 8:50 | done |
| 11.2 De-slopping a codebase | [[../../notes/deslop-a-codebase|How To De-Slop A Codebase Ruined By AI (with one skill)]] ([video](https://www.youtube.com/watch?v=3MP8D-mdheA)) | Matt Pocock | ~11:14 | done |

## Key concepts
_From the chapter notes._
- Codebase structure for agents
- Feedback loops (types, tests)
- Removing AI slop with a skill
- The codebase is the strongest prompt: it influences output more than AGENTS.md
- Three costs of a bad codebase: slow feedback, poor navigability, cognitive burnout
- The agent is a new starter with no memory, and you spawn many of them each day
- AI accelerates software entropy; code bases fall toward a ball of mud faster
- A shared vocabulary matters: module, interface, implementation, depth, seam, adapter
- Locality helps maintainers; leverage helps callers

## Related research
- [[research/codebase-not-ready-for-ai]]
- [[research/deslop-a-codebase]]

## Posts available
- [[posts/codebase-not-ready-for-ai]] (LinkedIn, X single, X thread)
- [[posts/deslop-a-codebase]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/04-agent-skills|Ch4: Agent skills]]

Up: [[book/outline]] · Path: [[study-path]]
