# Chapter 9: Trusting AI decisions: decision models
#chapter #part-iii #advanced

Part III: Agents in production · Level: Advanced · Pillars: Evals and reliability; Business-first AI · Status: **done**

## Overview
A model type that picks from a list and gives a probability per answer instead of generating text, and what that means for trust.

## Prerequisites
- [[book/chapters/07-evals-and-reliability|Ch7: Evals and reliability]]

## Videos
| Section | Video | Channel | Length | Status |
|---|---|---|---|---|
| 9.1 What Jev is | [[../../notes/what-is-jev|What Is Jev? The AI Model That Doesn't Generate Text]] ([video](https://www.youtube.com/watch?v=YGgNBcIgI4s)) | IBM Technology | 15:03 | done |
| 9.2 Can you trust its decisions | [[../../notes/problem-with-jev|The Problem with Jev: Can You Trust AI Decisions?]] ([video](https://www.youtube.com/watch?v=_yO_Q7qo0HQ)) | IBM Technology | ~12:53 | done |

## Key concepts
_From the chapter notes._
- 'System 1' style models (Kahneman)
- Probabilities over answer options
- Calibration and confidence
- Explainability
- **System One vs System Two** applied to AI: quick judgments vs deliberate reasoning
- **Output = probabilities over your options,** never free text
- **Multiple questions in one request,** answered at once: faster and cheaper than token-by-token JSON
- **LLMs give text to inspect; decision models give a number.** Different observability problem
- **Confidence ≠ evidence ≠ proof.**
- **Garbage in, confident garbage out:** inputs and model are attack surface

## Related research
- [[research/what-is-jev]]
- [[research/problem-with-jev]]

## Posts available
- [[posts/what-is-jev]] (LinkedIn, X single, X thread)
- [[posts/problem-with-jev]] (LinkedIn, X single, X thread)

## See also
- [[book/chapters/07-evals-and-reliability|Ch7: Evals and reliability]]

Up: [[book/outline]] · Path: [[study-path]]
