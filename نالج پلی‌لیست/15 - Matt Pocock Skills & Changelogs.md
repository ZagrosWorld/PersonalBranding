# 15 - Matt Pocock Skills & Changelogs

## Summary

### 1. Fundamentals & Architecture of AI Agent Skills

* **Procedural Knowledge vs. Semantic/Episodic Memory**: **LLMs** naturally possess **semantic memory** (world facts) and **episodic memory** (chat history), but lack **procedural knowledge**—the specific, multi-step instructions on how work actually gets executed. **Agent skills** fill this gap by providing reusable, version-controlled **procedural memory**.
* **Standard Skill File Layout**: Skills follow an open standard (`agent-skills.io`) centered around a **`skill.md`** file. This file requires **YAML frontmatter** containing mandatory **`name`** and **`description`** fields. Optional subdirectories include **`/scripts`** (executable Bash/Python/JS), **`/references`** (on-demand documentation), and **`/assets`** (templates and data).
* **Progressive Disclosure (Three Tiers)**: To prevent blowing through context token budgets, agents use **progressive disclosure** across three tiers:
  1. **Tier 1 (Metadata Only)**: Loads only the **name** and **description** of every skill at startup to act as a lightweight table of contents.
  2. **Tier 2 (Full Instructions)**: Reads the full **`skill.md` body** into context only when the user prompt matches the skill's description trigger.
  3. **Tier 3 (On-Demand Resources)**: Loads optional **`/scripts`**, **`/references`**, and **`/assets`** only when a specific task requires them.
* **User-Invoked vs. Model-Invoked Skills**: **Model-invoked skills** rely on context pointers in system descriptions, creating an automatic trigger mechanism but imposing **context load** on the model and introducing **unpredictability**. **User-invoked skills** (`disable_model_invocation: true`) keep skill descriptions completely hidden from the prompt, minimizing context overhead and unpredictability at the cost of higher **user cognitive load**.
* **The Four-Step Skill Checklist**:
  * **Trigger**: Decide whether the skill should be **model-invoked** or **user-invoked**.
  * **Structure**: Separate core **steps** from **reference material**. Keep **`skill.md`** minimal by moving branching reference material into external files linked via **context pointers**.
  * **Steering**: Use **leading words** (dense domain terminology) that the model repeats in its internal thinking traces to anchor behavior. Hide future steps to enforce thorough **leg work** on the current step.
  * **Pruning**: Audit skills to delete **duplication**, **sediment** (stale accrued notes), and **no-ops** (instructions that don't alter execution).

---

### 2. Planning & Domain Workflows: `/wayfinder`, `/grill-*`, `/teach`, & `/wizard`

* **`/wayfinder` (Multi-Session Planning & Fog of War)**: Built to plan large-scale software efforts that exceed a single agent context window. It charts an overall map in an issue tracker (GitHub, Linear, Jira) and clears the **fog of war** by working through a **frontier of decision tickets** across separate sub-sessions.
* **Wayfinder Ticket Types & Blockers**: Tasks are split into four discrete ticket types: **Grilling** (scope Q&A), **Research** (automated background investigation), **Prototype** (concrete exploratory code), and **Task** (real-world environment execution). **`/wayfinder`** enforces explicit **blocking relationships** between tickets so dependencies resolve in order.
* **9 Critical Mistakes in `/grill-*` Sessions**:
  1. **Confusing Low vs. High Fidelity**: Answering **high-fidelity questions** (how UI feels or complex state interactions) via text instead of using **prototyping handoffs**.
  2. **Over-scoping**: Planning massive features that push the LLM into the **dumb zone** (~120k tokens where attention degrades).
  3. **Passive Grilling**: Sitting back while the model bombards you with endless low-value questions instead of actively steering scope.
  4. **Over-Active Grilling**: Endless Q&A when you should get to code fast.
  5. **Discarding Session Context**: Clearing context without saving valuable design choices into a **PRD** or **handoff document**.
  6. **Using Weak Models**: Grilling relies heavily on a model's **parametric knowledge** (innate architectural judgment) and requires top-tier frontier models.
  7. **Failing to Grill in Parallel**: Running single threads sequentially instead of bouncing between **2–4 parallel grilling sessions** to multiply throughput.
  8. **Ignoring Context Limits**: Neglecting context window management and compaction barriers.
  9. **Skipping Feedback Loops**: Moving to code without establishing shared understanding.
* **`/teach` (Stateful Personalized Learning)**: A stateful skill that maintains persistent files across sessions to teach any topic while keeping the user in their **Zone of Proximal Development (ZPD)**. It maintains a **`mission.md`**, renders **interactive HTML lessons** with embedded widgets/quizzes, maintains a domain **`glossary.md`**, generates **cheat sheets (`solve-card`)**, and delegates real-world application to outside communities.
* **Specialized Stakeholder & Setup Skills**:
  * **`/wizard`**: Generates **deterministic interactive Bash scripts** to walk humans through sensitive provisioning (AWS, API keys) safely without LLM hallucinations or key leaks.
  * **`/to-questionnaire`**: Extracts decisions from technical grilling sessions into clean markdown/docs for non-AI human stakeholders.

---

### 3. Rapid Feedback & Context Isolation: `/prototype`, `/handoff`, & `/wait-what`

* **`/prototype` (High-Fidelity Throwaway Code)**: Replaces speculative spec-writing with cheap, concrete throwaway code on temporary branches.
  * **UI Prototypes**: Generates **radically different UI variations** (A/B/C options) directly inside live application routes, complete with an interactive floating switcher button.
  * **Logic Prototypes**: Builds tiny interactive CLI terminal apps to test complex backend state machines and business logic.
* **`/handoff` (Context Window Preservation)**: Summarizes an agent's current state into a disposable markdown file saved strictly in the OS temporary directory (`/tmp/`).
* **Why `/handoff` Outperforms Built-in Compaction**: Native compaction stacks layers of summary sediment inside a single growing context window. **`/handoff`** isolates a specific sub-task into a brand new agent session, keeping the main thread clean and enabling **DIY sub-agent patterns** (grilling → prototype session → handoff back to grilling).
* **Key Guidelines for `/handoff` Artifacts**: Includes a **suggested skills** section for the next agent, **references external files by path/URL** rather than duplicating text, and **redacts sensitive API keys and PII**.
* **`/wait-what` (Curing Model Verbosity)**: Forces overly verbose models (such as Opus) to communicate concisely using **ASD-STE100 (Simplified Technical English)** and ground responses in the codebase **`glossary.md`**.

---

### 4. End-to-End Software Development Lifecycle (SDLC) & Version Changelogs

#### Core SDLC Workflow Sequence
The complete Pocock skill pipeline follows a structured path:
1. **`/wayfinder`** or **`/grill-with-docs`** (High-level architecture & map charting)
2. **`/to-spec`** (Compiling map decisions into a detailed specification)
3. **`/to-tickets`** (Breaking specs down into discrete implementation tasks)
4. **`/implement`** or **`/implement-spec`** (Executing code changes via TDD)
5. **`/code-review`** (Auditing code changes against standards and spec)
6. **`/pr`** (Packaging changes for human review)
7. **`/retro`** (Refining repo configuration and token efficiency)

#### Key Version Updates & Releases
* **v1.1 Release**:
  * Renamed `/to-prd` to **`/to-spec`** and `/to-issues` to **`/to-tickets`** to reflect precise software terminology.
  * Introduced **`/implement`** for single-ticket TDD execution and **`/research`** to spawn background sub-agents for information gathering.
  * Updated **`/code-review`** to explicitly scan for **Martin Fowler’s Refactoring smells** (e.g., feature envy, primitive obsession, message chains).
  * Made **`/tdd`** reference-only, separating refactoring into the review phase.
* **v1.2 Release**:
  * Launched the official **Claude Code plugin marketplace** distribution and added sidecar **`OpenAI.yaml`** files for Codex compatibility.
  * Updated **`/grill-me`** to use **graph-based round questioning**, asking multiple non-dependent questions per turn with emoji badges to eliminate turn-by-turn latency.
  * Expanded `/writing-great-skills` into **`/writing-for-agents`**.
* **v1.3 Release**:
  * **`/implement-spec`**: An automated sub-agent orchestrator that reads ticket graphs, sets up integration branches, spawns sub-agents to implement tasks in parallel using worktrees, and compiles code reviews.
  * **`/pr`**: Formats pull requests with **Show Me pseudo-code diagrams**, **before/after verification evidence**, **merge danger ratings** (one-way vs. two-way doors), and **blast radius assessments**.
  * **`/retro`**: Runs retrospective audits over agent logs to detect **navigability bottlenecks**, **missing CI checks**, **token waste**, and **stale instructions**.
  * **Glossary Standardization**: Renamed all `context.md` files across the ecosystem to **`glossary.md`** to eliminate ambiguity.

### New source: mattpocock/skills: A complete AI Coding workflow, end-to-end

#### 1. Overview & Installation

* **Repository Popularity & Purpose**: The Matt Pocock skills repository serves as an open suite of AI agent workflows designed to guide developers through a structured coding lifecycle.
* **CLI Installation**: Skills are installed via Node.js using the command **`npx skills@latest add mattpocock/skills`** (driven by Vercel’s `skills.sh` installer).
* **Skill Categories**: The installer provides **38 total skills** divided into two categories: **Matt Pocock Skills** (blessed, stable public skills) and **Experimental Skills** (subject to change or deletion).
* **Agent Compatibility**: Supports universal agents including **Claude Code**, Cursor, and Codex.
* **Installation Scope**: Offers **Project skills** (recommended for teams to maintain identical skill sets across a project) and **Global skills** (recommended for solo developers via **symlinking**).
* **Minimal Context Footprint**: Because most skills are **user-invoked** (triggered manually via slash commands), skill descriptions add a minimal context load of roughly **660 tokens** total.

---

#### 2. Repository Infrastructure & Configuration

* **Setup Script**: Running **`setup-mattpocock-skills`** configures local repository documentation and tracking dependencies.
* **Issue Tracker Integration**: Automatically connects to any preferred tracking system—including **Jira**, **Linear**, or **local markdown files**.
* **Triage & Domain Docs**: Establishes repository triage labels and sets up domain documentation consisting of **`context.md`** and **ADRs (Architectural Decision Records)**.
* **Single vs. Multi-Context**: Recommends **Single Context** for 99% of repositories, reserving **Multi-Context** for large monorepos with distinct bounded domains.
* **Harness Integration**: Automatically updates local agent guidelines (e.g., **`claude.md`**) with direct links to agent documentation and issue tracking folders.

---

#### 3. Context Budgeting & Self-Guided Assistance

* **The `ask-matt` Skill**: Functions as "Matt in a skill," allowing developers to query the agent for guidance on workflow sequences, setup troubleshooting, and best practices.
* **The "Smart Zone" Token Threshold**: Defines the effective model reasoning boundary at **~140k tokens**. Exceeding 140k tokens leads to **attention degradation**, hallucinations, and diminished execution quality.
* **Context Hygiene**: Recommends running distinct tasks across separate context windows and invoking **`/clear`** between execution steps.

---

#### 4. The Main End-to-End Workflow Pipeline

+-------------------------------------------------------------------------------+
| 1. /grill-with-docs                                                           |
|    Interviews developer & records decisions in context.md / ADRs              |
+---------------------------------------+---------------------------------------+
                                        |
                   [Fits in 140k token Smart Zone?]
                                        |
                    ┌───────────────────┴───────────────────┐
                    │ YES                                   │ NO
                    ▼                                       ▼
         +--------------------+                   +-------------------+
         | Direct Execution   |                   | 2. /to-spec       |
         | /implement         |                   | Compresses discussion
         +--------------------+                   | into issue spec   |
                                                  +---------+---------+
                                                            │
                                                            ▼
                                                  +-------------------+
                                                  | 3. /to-tickets    |
                                                  | Slices spec into  |
                                                  | single-zone tickets|
                                                  +---------+---------+
                                                            │
                                                            ▼
                                                  +-------------------+
                                                  | 4. /implement     |
                                                  | Runs TDD & tests  |
                                                  | per ticket        |
                                                  +---------+---------+
                                                            │
                                                            ▼
                                                  +-------------------+
                                                  | 5. /code-review   |
                                                  | Sub-agent checks  |
                                                  | spec & code smells|
                                                  +-------------------+

##### Step 1: Ideation & Interview (`/grill-with-docs`)
* **Stateful Scope Grilling**: Initiates projects by interviewing the developer to turn high-level or vague ideas into defensible execution plans.
* **Decision Recording**: Explores the codebase and persistently records architectural decisions in **`context.md`** and **ADRs**.
* **Prototyping Bridge**: If questions require runnable visual or logic answers, the flow bridges to **`/prototype`** via **`/handoff`** before returning to planning.

##### Decision Fork: Single-Session vs. Multi-Session
* **Single-Session Flow**: If the total scope fits comfortably within one **Smart Zone (~140k tokens)**, the developer can skip spec/ticket generation and invoke **`/implement`** directly.
* **Multi-Session Flow**: If the scope exceeds a single context window, the developer transitions to **`/to-spec`** and **`/to-tickets`** to break down the work.

##### Step 2: Specification Compilation (`/to-spec`)
* **Context Compression**: Takes the entire grilling conversation (e.g., 46k+ tokens) and compresses it into a structured **product specification document** saved in the issue tracker.
* **Spec Structure**: Outlines problem statements, proposed solutions, user stories, implementation decisions, and testing criteria.

##### Step 3: Work Slicing (`/to-tickets`)
* **Granular Ticket Breakdown**: Slices the spec document into discrete, manageable **implementation tickets**.
* **Smart Zone Slicing**: Configures each ticket so that its scope matches the capacity of a single **Smart Zone context window**.

##### Step 4: Ticket Execution (`/implement`)
* **Context-Cleared Execution**: Developers clear the session context between tickets and execute **`/implement`** on individual ticket tasks.
* **Automated Verification**: Automatically runs builds, typechecks, unit tests, and acceptance criteria verification scripts.

##### Step 5: Automated Dual-Axis Review (`/code-review`)
* **Automated Sub-Agent Delegation**: Instantiates **`/code-review`** inside isolated sub-agents to avoid confirmation bias from the primary coding agent.
* **Dual-Axis Inspection**:
  1. **Spec Compliance**: Cross-checks implemented code directly against original spec acceptance criteria to prevent dropped requirements.
  2. **Coding Standards**: Audits code quality against repository standards or **Martin Fowler refactoring code smells**.
* **Branch Commit**: Automatically commits verified, reviewed changes directly to the active git branch.


## Keywords, Connections, Behaviors & Flows

Here is an exhaustive, source-grounded extraction of the concepts, connections, behaviors, and step-by-step processes from all the provided videos.

---

### 1. Keywords & Short Definitions

* **Agent Skills**: Open-standard markdown files (`skill.md`) that furnish AI agents with **procedural memory**—the multi-step instructions, rules, and execution judgment required to complete repeatable work [208–212, 218].
* **Procedural Memory / Knowledge**: Knowledge of **how work actually gets done** (order of operations, multi-step workflows, execution criteria), contrasting with **semantic memory** (factual knowledge) and **episodic memory** (chat interaction history) [208, 218, 220–221].
* **`skill.md`**: The primary markdown configuration file in a skill directory containing mandatory **YAML frontmatter** and body instructions written in plain text [210–212].
* **YAML Frontmatter**: The mandatory metadata block at the top of a `skill.md` file containing **`name`** and **`description`** fields (plus optional parameters such as `author`, `version`, or `disable_model_invocation`) [53, 210–211].
* **Progressive Disclosure**: A three-tier loading mechanism (**Tier 1**: metadata/name & description at startup; **Tier 2**: full `skill.md` body on trigger match; **Tier 3**: optional `/scripts`, `/references`, and `/assets` on demand) that prevents context window bloat [213–216].
* **Model-Invoked Skills**: Skills whose descriptions are loaded into the agent's startup context pointer list, enabling the LLM's own reasoning to automatically trigger the skill when a task matches [52, 214–215].
* **User-Invoked Skills**: Skills configured with `disable_model_invocation: true` (or `allow_implicit_invocation: false`), keeping their descriptions hidden from the agent's context until manually invoked by the human user [53–55, 180–181].
* **Context Load vs. Cognitive Load**: **Context load** is the token overhead and reasoning distraction placed on the LLM by loaded descriptions; **cognitive load** is the mental effort required by the human developer to memorize and manually trigger specific skills [54–55].
* **Smart Zone vs. Dumb Zone**: Context window efficiency ranges. The **Smart Zone** (~0 to ~120k tokens) maintains sharp focus and clear attention relationships; the **Dumb Zone** (above ~120k tokens up to 1M tokens) suffers from degraded, unfocused model attention [3–4, 37].
* **Compaction (`compact`)**: A harness feature that compresses a long conversation down to a summary nugget inside the active session, leaving cumulative **sediment** over repeated uses [4–6].
* **`/handoff`**: A skill that compresses active session state into a temporary markdown document saved in the operating system's temp directory (`/tmp/`), enabling seamless transfer to a fresh session or sub-agent without context pollution [1, 7–12, 148–151].
* **DIY Sub-Agent Pattern**: A technique where a parent session uses `/handoff` to delegate a sub-task (e.g., prototyping) to a separate session, which then uses `/handoff` back to return compressed learnings to the parent planner [8–10, 151].
* **`/wayfinder`**: A multi-session project planning skill that charts a shared map of decision tickets in an issue tracker (GitHub, Linear, Jira) to systematically resolve the **fog of war** across separate agent sessions [15, 18–20, 171].
* **Fog of War**: The ambiguity and unknown decision dependencies inherent in large software efforts that must be resolved prior to final implementation.
* **Decision Tickets vs. Implementation Tickets**: **Decision tickets** (Research, Prototype, Grilling, Task) resolve ambiguities to create a spec in `/wayfinder` [18–19, 23–24, 29, 172]; **implementation tickets** are generated from a completed spec by `/to-tickets` for coding.
* **Wayfinder Ticket Types**:
  * **Grilling**: Interactive discussion over architectural scope and implementation details.
  * **Research**: Information gathering executed autonomously by background sub-agents.
  * **Prototype**: Low-cost, concrete throwaway code (UI or backend logic) built to raise feedback fidelity [18, 23–24, 172].
  * **Task**: Real-world operations, cloud configuration, or human-dependent tasks.
* **Low-Fidelity vs. High-Fidelity Questions**: **Low-fidelity questions** (e.g., route URLs, schema attributes) are answerable via text Q&A; **high-fidelity questions** (e.g., UI feel, visual grouping, state machine UX) require concrete prototypes to evaluate effectively [33–35, 72–73].
* **`/grill-me` & `/grill-with-docs`**: Relentless scope Q&A skills. `/grill-me` is stateless; `/grill-with-docs` is stateful (persists architectural decision records and a domain `glossary.md`) [32, 53, 135, 164–166, 183–185].
* **Graph-Based Round Questioning**: The upgraded `/grill-me` format where non-dependent questions are presented in rounds with visual badges (Q1, Q2) to minimize turn-by-turn latency [184–185].
* **`/prototype`**: A skill that generates throwaway spikes—UI variations (A/B/C toggle options on live routes) or CLI terminal apps for backend state machines [72, 75, 81, 152–154].
* **`/teach`**: A stateful skill that guides users through learning a topic within their **Zone of Proximal Development (ZPD)** using interactive HTML lessons, `mission.md`, learning records, a `glossary.md`, and cheat sheets (`solve-card`) [133, 136–141].
* **Zone of Proximal Development (ZPD)**: The educational state where lessons are appropriately challenging without overwhelming or intimidating the learner.
* **`/wait-what`**: A skill that cures model verbosity and confusing jargon by enforcing **ASD-STE100 (Simplified Technical English)** and grounding responses in the project's `glossary.md` [181–183].
* **`/wizard`**: A skill that generates deterministic, interactive Bash scripts to safely walk humans through sensitive setup tasks (cloud provisioning, API keys) without LLM hallucinations or credential leaks [187–188].
* **`/to-questionnaire`**: A skill that extracts technical grilling decisions into readable markdown/docs for non-AI human stakeholders [188–190].
* **`/to-spec` & `/to-tickets`**: Formerly `/to-prd` and `/to-issues`. `/to-spec` compiles decision maps/grilling into a complete specification [26, 162–163]; `/to-tickets` breaks specifications down into actionable sub-agent development tickets.
* **`/implement` & `/implement-spec`**: `/implement` executes a single ticket using Test-Driven Development (TDD); `/implement-spec` orchestrates an entire spec by reading ticket graphs, setting up integration branches, and spawning sub-agents across Git worktrees to code in parallel [194–196].
* **`/code-review`**: A dual-axis audit skill inspecting code against **Coding Standards** (including Martin Fowler's Refactoring smells) and **Specification Compliance** [159–160, 168–169].
* **Refactoring Smells**: Standard code smells identified by Martin Fowler (e.g., mysterious name, feature envy, primitive obsession, message chains, middleman, data clumps) used as leading words to steer agents during review.
* **`/pr`**: A pull request generation skill featuring **Show Me pseudo-code diagrams**, **before/after verification evidence**, **merge danger ratings (one-way vs. two-way doors)**, and **blast radius assessments** [197–200].
* **One-Way Door vs. Two-Way Door**: A risk classification in `/pr`. **Two-way doors** are easily reversible refactors/changes; **one-way doors** are high-risk actions (data deletion, external API side-effects, costly rollbacks) [198–200].
* **`/retro`**: A retrospective audit skill that analyzes recent agent execution logs to uncover hidden inefficiencies, token waste, missing CI checks, navigability issues, and stale/no-op instructions [201–206].
* **Leading Words**: Concise, domain-dense terminology embedded in skills (e.g., "vertical slice", "ASD-STE100", "primitive obsession") that the LLM repeats in its thinking traces to steer behavior [61–63, 169, 182].
* **Pruning**: Deleting duplication, accrued sediment, and no-op instructions from skills to keep `skill.md` files minimal [51, 66–68].
* **No-Ops**: Skill instructions that consume token space but do not actually alter or improve agent behavior [51, 67–68].
* **Sediment**: Accrued, redundant, or stale notes and instructions that accumulate in markdown files or compacted context windows over time.
* **`glossary.md`**: Standardized domain term definitions file (renamed from `context.md` in v1.3 to eliminate vagueness) [59, 139, 182, 200–201].

---

#### Added from: mattpocock/skills: A complete AI Coding workflow, end-to-end

Here is an exhaustive, source-grounded extraction of the concepts, connections, behaviors, and step-by-step processes from the official tutorial for the **`mattpocock/skills`** ecosystem.

---


* **`npx skills@latest add mattpocock/skills`**: The command-line command (powered by Node.js and Vercel’s `skills.sh` installer) used to install the skills repository.
* **User-Invoked Skills**: Skills that are triggered manually via slash commands rather than automatically polluting the LLM's system prompt, keeping the startup context overhead extremely light (**~660 tokens** total across 38 skills).
* **`setup-mattpocock-skills`**: The repository setup command executed after installation to configure local issue tracking, triage labels, domain documentation, and agent harness files.
* **Issue Tracker Integration**: The persistence layer where generated specs and tickets are stored; supports **local markdown files**, **Jira**, **Linear**, or **GitHub**.
* **Single Context vs. Multi-Context**: Domain documentation configurations in `setup-mattpocock-skills`. **Single Context** is recommended for 99% of repositories, while **Multi-Context** is reserved for large monorepos with multiple bounded contexts.
* **`ask-matt`**: A self-guided helper skill ("Matt in a skill") that acts as an interactive assistant to answer questions about setup, workflow order, and repository best practices.
* **The "Smart Zone"**: The optimal reasoning boundary of an LLM (**~140k tokens**). Exceeding 140k tokens leads to **attention degradation**, hallucinations, and lower quality execution.
* **`/grill-with-docs`**: A stateful ideation skill that interviews the developer to refine vague ideas into concrete plans, persistently recording decisions in **`context.md`** and **ADRs (Architectural Decision Records)**.
* **`/to-spec`**: A context-compression skill that condenses a long grilling conversation (e.g., 46k+ tokens) into a structured **product specification document** within the issue tracker.
* **`/to-tickets`**: A planning skill that breaks a completed spec down into discrete, manageable **implementation tickets**, each sized to fit within a single Smart Zone context window.
* **`/implement`**: An execution skill that runs automated builds, typechecks, and unit tests for a ticket, then triggers automated code review before committing changes.
* **`/code-review`**: A dual-axis audit skill executed inside isolated sub-agents to verify code against original spec acceptance criteria and **Martin Fowler refactoring code smells**.
* **Sub-Agents**: Isolated LLM agent instances spawned to perform specific secondary tasks (such as code reviews) to prevent confirmation bias from the main coding agent.

---


### 2. Connections Between Topics & Videos

```
+-----------------------------------------------------------------------------------+
|                              THE PRE-SPEC PHASE                                   |
|                                                                                   |
|  [Vague Idea / Epic Goal]                                                         |
|         │                                                                         |
|         ▼                                                                         |
|  /wayfinder (Multi-Session Decision Map) ──or──> /grill-with-docs (Single Session)|
|         │                                                 │                       |
|         ├───────────────────────┐                         │                       |
|         ▼                       ▼                         │                       |
|  [Research Sub-Agents]   [High-Fidelity Questions?]        │                       |
|                                 │                         │                       |
|                                 ▼                         │                       |
|                          /handoff -> /prototype           │                       |
|                                 │                         │                       |
|                                 ▼                         │                       |
|                          /handoff back to Planner         │                       |
|                                 │                         │                       |
|                                 └─────────────────────────┴───────────────┐       |
+---------------------------------------------------------------------------│-------+
                                                                            │
+---------------------------------------------------------------------------│-------+
|                              THE SDLC EXECUTION PIPELINE                  │       |
|                                                                           ▼       |
|                                                                        /to-spec   |
|                                                                           │       |
|                                                                           ▼       |
|                                                                      /to-tickets  |
|                                                                           │       |
|                                                                           ▼       |
|                                                      /implement  or  /implement-spec
|                                                           │               │       |
|                                                           └───────┬───────┘       |
|                                                                   ▼               |
|                                                             /code-review          |
|                                                                   │               |
|                                                                   ▼               |
|                                                                  /pr              |
|                                                                   │               |
|                                                                   ▼               |
|                                                                 /retro            |
+-----------------------------------------------------------------------------------+
```

#### A. Context Window Management & Sub-Agent Architectures
* **Context Degradation & Isolation**: Long-running agent sessions drift from the **Smart Zone (~120k tokens)** into the **Dumb Zone**, where attention relationships degrade [3–4, 37]. While harness **`compact`** saves state inside a single thread, it leaves cumulative **sediment** [4–5]. **`/handoff`** resolves this by dumping compressed context to `/tmp/` and spawning fresh, isolated sessions [1, 7, 148–150].
* **Orchestration Scaling**: This context isolation principle directly enables **`/wayfinder`** and **`/implement-spec`**. Both tools rely on sub-agents and worktrees to keep individual sessions scoped inside the Smart Zone rather than cramming full epics into a single context window [16, 22, 192–196].

#### B. The Pre-Spec & Planning Pipeline (`/wayfinder`, `/grill-*`, `/prototype`, `/to-spec`)
* **Clearing the Fog**: Broad feature requests start wrapped in fog. Developers choose between **`/grill-with-docs`** (for single-session scope) or **`/wayfinder`** (for multi-session, large-scale work with decision ticket graphs) [16, 26–27, 170–171].
* **High-Fidelity Interlingua**: When grilling encounters **high-fidelity questions** (visual layout, UI interaction, complex state machines), it triggers a **prototyping handoff** via **`/prototype`** [8–9, 35, 74, 150–153, 172].
* **Spec Compilation**: Once all decision tickets resolve, accumulated learnings compile into a buildable specification using **`/to-spec`** (formerly `/to-prd`), which maintains context pointers back to primary decision tickets [26, 27, 129, 162–163].

#### C. Execution & Verification (`/to-tickets`, `/implement`, `/code-review`, `/pr`, `/retro`)
* **Pipeline Sequence**: The specification from `/to-spec` is broken into discrete implementation tickets via **`/to-tickets`** (formerly `/to-issues`).
* **Development & Review**: Tickets are executed individually using **`/implement`** (or concurrently via **`/implement-spec`** sub-agents in Git worktrees) via TDD [167, 194–196]. Implemented code is passed through **`/code-review`**, auditing along dual axes (Coding Standards / Martin Fowler smells vs. Spec Compliance) [159–160, 168–169].
* **PR & Retrospective**: Approved code is packaged into pull requests using **`/pr`**, featuring Show Me pseudo-code diagrams, runtime verification evidence, and merge risk ratings [197–200]. Periodically, **`/retro`** audits recent execution logs to continuously refine repository guidelines, fix broken CI checks, and prune token waste [202–206].

#### D. Skill Design Theory & Human-in-the-Loop Integration
* **Architectural Foundation**: Structural principles from *Building Great Agent Skills* (Trigger, Structure, Steering, Pruning) underpin the release upgrades across changelogs v1.1, v1.2, and v1.3 [50–51].
* **Stateful vs. Interactive Skills**: Stateful skills such as **`/teach`** and **`/grill-with-docs`** maintain persistent workspace files (`glossary.md`, `mission.md`, ADRs) across sessions [134–136, 182, 200–201]. Interactive skills like **`/wizard`** (deterministic scripts for credentials/cloud setup) and **`/to-questionnaire`** (exporting technical decisions for non-AI stakeholders) bridge agent execution with human safety and team collaboration [187–190].

---

#### Added from: mattpocock/skills: A complete AI Coding workflow, end-to-end


|                            INSTALLATION & REPO SETUP                              |
|  npx skills@latest add ──> setup-mattpocock-skills ──> Issue Tracker & Domain Docs |
|  (User-Invoked = ~660 Tokens Context Load)             (Single Context / ADRs)    |
                                          │
                                          ▼
|                               IDEATION & PLANNING                                 |
|  /grill-with-docs (Interviews developer & updates context.md / ADRs)              |
|        │                                                                          |
|        └─► [Needs runnable visual/logic answer?] ─► /handoff ─► /prototype        |
                                          │
                        [Fits in ~140k Token "Smart Zone"?]
                                          │
                 ┌────────────────────────┴────────────────────────┐
                 │ YES                                             │ NO
                 ▼                                                 ▼
+---------------------------------+               +---------------------------------+
|      SINGLE-SESSION EXECUTION   |               |     MULTI-SESSION EXECUTION     |
|                                 |               |                                 |
|  /implement                     |               |  1. /to-spec (Compress to spec) |
|  (Runs build, tests, & review)  |               |  2. /to-tickets (Slice to budget|
|                                 |               |  3. /clear (Clear context)      |
|                                 |               |  4. /implement (Per ticket)     |
+---------------------------------+               +---------------------------------+
                 │                                                 │
                 └────────────────────────┬────────────────────────┘
                                          │
                                          ▼
|                           VERIFICATION & COMMITMENT                               |
|  /code-review (Sub-Agents audit Spec Criteria + Martin Fowler Code Smells)        |
|        │                                                                          |
|        ▼                                                                          |
|  Git Branch Commit                                                                |

* **Installation (`npx skills`) → Repository Setup (`setup-mattpocock-skills`)**: Downloading the skill suite sets up local skill binaries, which are then connected to the repository via `setup-mattpocock-skills` to establish local issue tracking, triage labels, and domain documentation.
* **User-Invoked Design → Minimal Token Overhead**: Because skills are triggered manually by slash commands rather than spilling into system descriptions, installing all 38 skills consumes only **~660 tokens** of context overhead.
* **Self-Guided Assistance (`ask-matt`) → Workflow Execution**: If a developer is unsure of how to execute a project step, running `ask-matt` provides tailored instructions on navigating the workflow sequence.
* **`/grill-with-docs` → `/prototype` Bridge**: If architectural grilling encounters questions requiring runnable code or visual UI answers, the session bridges to **`/prototype`** via **`/handoff`** before returning to complete the interview.
* **The Smart Zone (~140k tokens) Fork**:
  * **Single-Session Flow**: If the grilling session and implementation fit within the ~140k token Smart Zone, the developer can skip spec/ticket creation and call **`/implement`** directly.
  * **Multi-Session Flow**: If the work exceeds ~140k tokens, the developer calls **`/to-spec`** to compress the discussion into a spec file, calls **`/to-tickets`** to slice the work, and clears the session context before running **`/implement`** on each ticket [12–16].
* **`/implement` → `/code-review` Sub-Agent Isolation**: Running `/implement` triggers `/code-review` in clean sub-agents to avoid confirmation bias from the main coding agent, checking changes against spec requirements and Martin Fowler refactoring smells before committing to git.

---


### 3. Behaviors (Agents, Systems, & Humans)

#### A. AI Agent Behaviors
* **Progressive Disclosure**: Agents must load skill assets lazily—metadata at startup, full `skill.md` body on trigger match, and external resources on demand [213–216].
* **Procedural Compliance**: Agents must follow step-by-step instructions and enforcement gates rather than guessing or outputting monolithic code prematurely [208–209, 211].
* **Steering via Leading Words**: Agents should adopt specialized terminology (e.g., "vertical slice", "message chains", "ASD-STE100") and echo it back in internal reasoning traces to anchor behavior [61–63, 169, 182].
* **Leg Work Enforcement**: Agents must complete the current step thoroughly before attempting downstream steps; hiding future steps prevents eager jumping to implementation [64–65, 165].
* **Concise & Grounded Output**: When triggered by `/wait-what`, agents must eliminate LLM verbosity, speak in ASD-STE100, and strictly reference terms in `glossary.md` [182–183].
* **Graph-Based Questioning**: In `/grill-me`, agents must group non-dependent questions into rounds with visual badges (Q1, Q2) to optimize response speed [184–185].

#### B. System & Harness Behaviors
* **Context Compaction**: Harnesses compact long conversations into summary nuggets, accumulating sediment layers across compactions [4–5].
* **Isolation via Temporary Storage**: `/handoff` writes disposable temporary files to system temp (`/tmp/`), explicitly preventing repository pollution.
* **Worktree & Sub-Agent Concurrency**: `/implement-spec` spawns sub-agents in isolated Git worktrees to execute ticket graphs concurrently without workspace state collisions.
* **Deterministic Script Execution**: `/wizard` generates pure Bash scripts that run locally without LLM inference calls to safely handle API keys and cloud credentials [187–188].

#### C. Human Developer & User Behaviors
* **Active Steering**: Developers must lead grilling sessions actively, setting scope boundaries and shutting down runaway low-fidelity questions rather than passively answering hundreds of questions.
* **Fidelity Management**: Developers must recognize when a question cannot be resolved in text (high-fidelity) and trigger a `/prototype` handoff instead of over-discussing [8–9, 34–35, 73–74].
* **Context Budgeting**: Developers must keep sessions within the Smart Zone (~120k tokens) and proactively hand off or compact before reaching attention degradation [3–4, 37, 45].
* **Parallel Session Execution**: Experienced developers should run 2 to 4 parallel sessions (e.g., bouncing between grilling threads or research sub-agents) to multiply throughput [43–44, 46, 97–98].
* **Preserving Decisions**: Developers must never clear context without saving valuable decisions into a spec, PRD, or handoff document [40–41].
* **Pruning & Skill Hygiene**: Maintainers must audit skills to eliminate duplication, accrued sediment, and non-functional no-ops [66–68].
* **Human-in-the-Loop Auditing**: Developers must audit untrusted skill code prior to execution [221–222] and use `/retro` to review agent execution logs with human judgment.

---

#### Added from: mattpocock/skills: A complete AI Coding workflow, end-to-end


##### A. AI Agent Behaviors
* **User-Invoked Restraint**: Agents keep system prompt overhead low (**~660 tokens**) by avoiding excessive description leaching into startup context windows.
* **Stateful Decision Logging**: During `/grill-with-docs`, agents explore the codebase and log structural decisions directly into **`context.md`** and **ADRs**.
* **Sub-Agent Isolation**: Systems spawn fresh, independent sub-agent sessions for code reviews to prevent confirmation bias (since agents resist criticizing code they just wrote).
* **Dual-Axis Auditing**: Sub-agents strictly cross-check pull requests against both **original spec acceptance criteria** and **Martin Fowler code smells**.

##### B. Developer & User Behaviors
* **Context Budgeting**: Developers must actively manage context token limits, keeping tasks inside the **~140k "Smart Zone"** to avoid model performance degradation.
* **Context Clearing**: Developers should run **`/clear`** between individual implementation tickets to ensure each coding session starts with a clean context window.
* **Interactive Scope Alignment**: Developers answer grilling questions until both the developer and the agent reach a verified shared understanding.
* **Appropriate Installation Scope Selection**: Developers select **Project scope** when working in teams to keep skill sets identical across team members, or **Global scope with symlinks** for solo work.

##### C. System & Harness Behaviors
* **Installer Automation**: `skills.sh` via `npx` automatically configures skills across universal agent platforms (Claude Code, Cursor, Codex).
* **Issue Tracker Agnosticism**: Setup scripts dynamically write specs and tickets to **local markdown files**, **Jira**, **Linear**, or **GitHub** depending on local repository configuration.
* **Harness Link Updates**: Setup scripts append direct domain documentation and issue tracking links to local harness files (e.g., **`claude.md`**).

---


### 4. Step-by-Step Flows & Processes

#### Process 1: The Core Pocock SDLC Workflow
1. **Pre-Spec Planning**: Run `/wayfinder` (for multi-session, foggy epics) or `/grill-with-docs` (for single-session scope) [18, 26, 166–167, 170–171].
2. **High-Fidelity Resolution**: Trigger `/prototype` via `/handoff` if high-fidelity UI/logic questions arise [8–9, 35, 150–153].
3. **Specification Compilation**: Execute `/to-spec` on the completed map or grilling context to generate a comprehensive spec document [26, 162–163].
4. **Ticket Breakdown**: Execute `/to-tickets` on the spec to generate granular implementation subtasks.
5. **Development Execution**: Run `/implement` (single-ticket TDD) or `/implement-spec` (automated parallel sub-agents across worktrees) [167, 194–196].
6. **Dual-Axis Review**: Run `/code-review` to audit standard compliance (Refactoring smells) and spec compliance [159–160, 168–169].
7. **Pull Request Packaging**: Run `/pr` to generate visual Show Me diagrams, before/after verification evidence, and merge danger ratings [197–200].
8. **Continuous Optimization**: Periodically run `/retro` over session logs to prune repo bloat, token waste, and missing CI checks [202–206].

#### Process 2: The Four-Step Skill Writing & Auditing Checklist
1. **Trigger Phase**: Choose between **model-invoked** (context pointer in description) and **user-invoked** (`disable_model_invocation: true` / `allow_implicit_invocation: false`) based on context load vs. cognitive load trade-offs [50, 53–55, 68].
2. **Structure Phase**: Separate core **steps** from **reference material**. Keep `skill.md` minimal by hiding branching reference docs behind external context pointers [56–60, 68].
3. **Steering Phase**: Embed **leading words** (dense domain terminology) that the model repeats in its thinking traces. Enforce leg work on the current step by hiding downstream steps [61–65, 68].
4. **Pruning Phase**: Perform a deletion pass to remove **duplication**, **sediment** (accrued stale notes), and **no-ops** (instructions that don't alter execution) [66–69].

#### Process 3: The `/wayfinder` Multi-Session Planning Process
1. **Destination Setting & Initial Grill**: Invoke `/wayfinder` with the desired end-state description; the agent explores the repo and grills the user on scope [21–22, 84–86].
2. **Map & Decision Ticket Generation**: The system creates a parent issue map and sub-issues categorized into 4 ticket types (Grilling, Research, Prototype, Task) with explicit blocking relationships [18–20, 23–25, 94–96].
3. **Frontier Execution**:
   * Research sub-agents run automatically in background sessions.
   * The user picks up open frontier decision tickets by running `/wayfinder <ticket-url>` in parallel sub-sessions [22–23, 97].
   * Prototyping handoffs are spawned if visual or state logic requires testing [23–24, 102–106, 110–113].
4. **Map Resolution & Spec Hand-off**: As decision tickets close, resolutions bubble up to the parent map. Once all fog is cleared, `/to-spec` compiles the map decisions into a final buildable spec linking back to primary source tickets [20, 25–27, 128–129, 131–132].

#### Process 4: The DIY Sub-Agent `/handoff` Pattern
1. The active session hits a specialized task, bug, or context limit (~120k tokens) [6–8, 150].
2. The user/agent invokes `/handoff` with a description of the downstream session goal [7–8, 13, 149].
3. The agent compiles active context into a temporary markdown document in `/tmp/`, omitting duplicated files and redacting sensitive PII/keys [1, 12, 148–149].
4. The user opens a fresh agent session, passes the temp file path, and executes the isolated task (e.g., building a prototype) [10, 150–151].
5. The downstream session runs `/handoff` back to the parent session, compressing key learnings into a handoff document for the original planner [9–10, 35, 151].

#### Process 5: The `/teach` Stateful Educational Flow
1. The user initiates a session with a learning objective (e.g., `teach me X`) [135–136].
2. The agent creates a `mission.md` file capturing student motivation and searches high-trust primary web resources.
3. The agent generates interactive HTML lessons in `/lessons` tailored to the student's Zone of Proximal Development (ZPD) with diagrams, callouts, and quizzes [136–137, 141].
4. The user completes the lesson and reports feedback; the agent records progress in `learning_records` [137–138].
5. The agent maintains a domain `glossary.md`, updates internal `notes.md` preferences, generates cheat sheets (`solve-card`), and delegates real-world application to external communities when wisdom is needed [138–139, 143].

#### Process 6: The `/implement-spec` Automated Sub-Agent Orchestration
1. The agent reads the target specification and ticket breakdown.
2. The agent performs initial codebase exploration via a lightweight sub-agent.
3. The agent creates a clean integration Git branch.
4. The agent identifies the task graph frontier and spawns parallel sub-agents to implement tickets using TDD inside isolated Git worktrees [195–196].
5. Sub-agents merge completed work back into the integration branch.
6. The orchestrator triggers `/code-review` on the full diff of the integration branch.
7. The orchestrator cleans up worktrees and generates a ready-to-review Pull Request via `/pr` [196–197].

#### Added from: mattpocock/skills: A complete AI Coding workflow, end-to-end


##### Process 1: Initial Repository Installation & Setup
1. Open the terminal in your target repository (works on both greenfield and brownfield codebases).
2. Run **`npx skills@latest add mattpocock/skills`**.
3. Select all official skills (and optional experimental skills), then select your target agents (e.g., Claude Code, Cursor, Codex).
4. Choose the installation scope: **Project** (for team repositories) or **Global** with **Symlink** (for solo developers).
5. Launch your agent session and run **`setup-mattpocock-skills`**.
6. Specify your preferred issue tracker (**local markdown**, **Jira**, or **Linear**).
7. Accept or configure triage labels.
8. Select domain documentation structure: **Single Context** (recommended for 99% of repos) or **Multi-Context** (for monorepos).
9. The script updates agent harness files (e.g., `claude.md`) with links to domain docs and issue tracking.

##### Process 2: The End-to-End Development Execution Flow
1. **Ideation & Grilling (`/grill-with-docs`)**:
   * Initiate `/grill-with-docs` with a high-level feature or refactoring idea.
   * The agent explores the codebase and asks iterative follow-up questions until a shared plan is reached, saving structural decisions to `context.md` and ADRs [9–11].
   * *(Optional: If questions require runnable UI or logic feedback, bridge to `/prototype` via `/handoff` before completing grilling).*
2. **Smart Zone Evaluation (~140k Tokens)**:
   * **Single-Session Branch**: If the remaining context window budget easily accommodates the implementation, run **`/implement`** directly.
   * **Multi-Session Branch**: If the work exceeds ~140k tokens, proceed to Step 3.
3. **Specification Compilation (`/to-spec`)**:
   * Run **`/to-spec`** to compress the grilling conversation (e.g., 46k+ tokens) into a detailed product specification document saved in your issue tracker.
4. **Work Slicing (`/to-tickets`)**:
   * Run **`/to-tickets`** to slice the specification into discrete implementation tickets, each scoped to fit inside a single Smart Zone context window.
5. **Context-Cleared Implementation (`/implement`)**:
   * Run **`/clear`** to reset the agent context window.
   * Execute **`/implement`** on a specific ticket. The agent performs TDD, executes builds, typechecks, and runs unit tests.
6. **Automated Sub-Agent Review (`/code-review`)**:
   * As part of `/implement`, the system automatically spawns a fresh sub-agent to run **`/code-review`**.
   * The sub-agent audits changes against spec acceptance criteria and Martin Fowler refactoring code smells.
7. **Git Commitment**:
   * Upon passing verification and review, the sub-agent automatically commits the changes to the active git branch.
