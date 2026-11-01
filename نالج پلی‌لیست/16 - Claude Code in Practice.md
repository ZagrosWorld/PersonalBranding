# 16 - Claude Code in Practice

## Summary

Here is a detailed, topic-organized summary of all 11 sources from your notebook, capturing their key architectural principles, workflows, and optimization techniques.

---

### 1. Agent Steering, Custom Skills & Context Architecture

* **Process & Workflow Over Pure Model Instructions**: Access to AI agents provides a fleet of engineers that have **no memory across sessions**. Establishing **strict, repeatable engineering processes** through custom skills is critical to keeping agents on track and driving code quality up.
* **Core Claude Code Skills**:
  * **`grill me`**: A concise three-sentence skill that forces the agent to **relentlessly interview the developer** across all branches of a **design tree** to resolve decision dependencies before writing code. If questions can be answered by inspecting the codebase, the agent explores the code first.
  * **`write a PRD`**: Takes grilled requirements, sketches **major system modules**, and drafts a **Product Requirements Document (PRD)** saved as a GitHub issue complete with problem statements and **agile user stories**.
  * **`PRD to issues`**: Converts destination PRDs into **thin vertical slices** (Kanban GitHub issues) with explicit **blocking relationships**, using the **tracer bullet analogy** to flush out unknown integration risks quickly.
  * **`TDD`**: Encourages a strict **red-green-refactor loop** where the agent designs clean module interfaces, writes failing tests first, and implements code until tests pass.
  * **`improve codebase architecture`**: Surfaces architectural friction (e.g., tightly coupled modules or scattered small files), identifies **deepening opportunities**, spawns **parallel sub-agents** to propose distinct interface designs, and creates refactor RFC issues.
* **Progressive Disclosure vs. File Bloat**: Placing thousands of lines of instructions in `agent.md` or `CLAUDE.md` wastes thousands of tokens on every single turn. **Skills (`skill.md`) use progressive disclosure**, exposing only their **name and description** (~50 tokens) to the initial context, fetching the full instructions only when the agent determines it needs the skill.
* **Empirical Skill Creation & Evaluation**:
  * **Never write skills upfront out of thin air**. Walk step-by-step through a manual execution with the agent, achieve a successful run, and then instruct the agent to **review its successful run and generate the `skill.md` (Skillception)**. Update skills recursively whenever bugs or edge cases recur.
  * Run `/skill doctor` and `plugin-eval` to benchmark skill performance against dummy files, **pruning decorative skills** that burn tokens without improving output quality.
* **Shifting Paradigms for Top Practitioners**:
  * Upfront **plan mode** is evolving; top engineers use a **concise 3-line brief** detailing the **Task**, **Guardrails**, and **Definition of Done (DoD)**, letting newer models plan while working.
  * Providing **executable verification scripts (`check_report`)** combined with `/goal` loops increases final output quality by **2–3x** by letting the agent self-correct until verification passes.
  * Keep `CLAUDE.md` under 200 lines as a **contents index** using **backticked file paths** rather than `@` imports for on-demand loading.
* **QuadCode Plugin Suite**:
  * **Ponytail**: Cuts token usage by over 50% without loss of accuracy.
  * **Omni Route**: Connects to 300+ free AI providers for model failover (providing up to 1.6B free tokens/month).
  * **Graphify**: Converts entire codebases into a **Knowledge Graph** to avoid redundant file reads.
  * **Agent Skills**: A suite of 24 stage-activated senior engineering skills created by Google’s former AI engineering director.

---

### 2. Requirements, Specifications & Domain-Driven Design (DDD)

* **Plan Mode Mechanics & Skepticism**:
  * **Plan mode disables file write privileges**, forcing the agent into read/explore mode to load its context with existing codebase patterns before touching code. It often uses **cheap, fast sub-agents (e.g., Haiku)** for exploration.
  * Serves as an interactive **rubber-ducking process** for developers to clarify vague requirements before execution.
  * **Concise Plan Rule**: Adding instructions to `CLAUDE.md` ("Make the plan extremely concise; sacrifice grammar for concision; list unresolved questions") shrinks 2,000-word plans down to **400 scannable words**.
* **Domain-Driven Design (DDD) & Ubiquitous Language**:
  * Building a **ubiquitous language dictionary file** (e.g., defining `ghost lesson`, `materialize`, `materialization cascade`, `session`, `listener`) bridges the terminology gap between human domain experts and LLM developers.
  * In greenfield projects (such as building the **Slopwatch** agent observability platform), defining **domain entity models** upfront in `context.md` prevents fuzzy data models in database schemas.
* **Interface-Driven Architecture**: Focus on **module service interfaces** (e.g., Effect-based backend write services) rather than implementation details to keep code testable and easy for AI to navigate.
* **Iterative QA vs. Upfront Specs**: Upfront specifications can never anticipate all runtime UI nuances or edge cases. Implementing an **in-app feedback button** that auto-generates structured GitHub issues allows parallel AI loops to fix bugs while the user continues QA.

---

### 3. Autonomous Execution, Sandboxing & AFK Factories

* **The AFK (Away-From-Keyboard) Challenge**: Running agents autonomously in background loops risks system damage (e.g., home directory deletion) or data exfiltration if run un-sandboxed in "YOLO mode".
* **Sand Castle Orchestrator**: An open-source TypeScript library for running AI coding agents safely within **isolated Docker sandboxes**.
* **Multi-Agent Pipeline Architecture**:
  1. **Planner Agent**: Scans open GitHub issues labeled for execution and outputs an unblocked implementation plan JSON.
  2. **Implementer Agent**: Executes the plan inside a Docker sandbox using TDD.
  3. **Reviewer Agent**: Conducts automated or cross-model code reviews (e.g., Codex reviewing Claude’s code).
  4. **Merger Agent**: Senior merger agent handles branch merging and resolves Git merge conflicts before closing issues.

---

### 4. Deterministic Controls, System Optimization & Hooks

* **System Prompt Bloat**: Default agent harnesses ship with massive system prompt overhead. Disabling unused system tools (such as plan mode toggles, `ask_user_question`, cron schedulers, dynamic workflows, remote control, and artifacts) in global `settings.json` reduces system prompt bloat from **25k down to ~8k tokens**, preventing agent distraction.
* **Deterministic Hooks vs. Prompt Rules**:
  * Putting CLI constraints or negative rules ("Do not use npm") in `CLAUDE.md` wastes non-deterministic instruction budget (~500 instruction capacity limit) without guaranteeing compliance.
  * **Claude Code Hooks**: Use `pre-tool-use` hooks in `settings.json` that execute bash scripts (e.g., `block-npm.sh`). When `npm` is run, the hook intercepts the command, outputs `"Use pnpm not npm"`, exits with code 2, and automatically redirects Claude to run `pnpm` deterministically.

---

### 5. Enterprise Code Review & Infrastructure at Scale

* **Anthropic's Internal Scale**: Merged pull requests grew from 2,500 to over **30,000 per day** while revert and incident rates dropped by **40%**. The core goal is for PRs to merge with **at most one human in the loop** (often the author).
* **6-Layer Check System**:
  1. **Pre-PR Verification**: Tests, builds, browser screenshots, sub-agent diff reviews, and `review.md` guidelines.
  2. **AI Review on PRs**: Parallel bug-hunting agents vote on diff findings; only consensus findings are posted.
  3. **Security Review**: Dedicated hard gate.
  4. **Automated CI Checks**: Linting, platform builds, type checks, and rollback instructions.
  5. **Risk-Tiered Human Approval**: Tiers set by change impact/blast radius rather than author (low-risk auto-cleared; ordinary needs 1 human; high-risk needs 2).
  6. **Merge Queue & Rollback Flags**: Staged deployment (internal -> 1k user latest channel -> stable channel) with instant feature flag rollbacks.
* **Mitigating AI Review Loops**: Prevent run-away AI review loops (such as a 50-round overnight loop nitpicking legacy code) by **capping review passes at 3**, flagging entire bug classes rather than individual lines, and suppressing repeated findings.
* **Seon & Antique**: Anthropic replaced Git on its 100GB mono-repo with **Seon** (in-house Git replacement) and **Antique** (review tool), reducing history footprint by **200x**.
* **OpenRouter Armor**: Beta tool call filter utilizing Typesafe’s Jev model to enforce tool-call safety policies deterministically.

### New source: Red Green Refactor is OP With Claude Code

Here is a detailed, topic-organized summary of **"Red Green Refactor is OP With Claude Code"** by Matt Pocock, covering all key points, workflow rules, and takeaways.

---

#### 1. Origins & Definition of Red-Green-Refactor (TDD)
* **A 20- to 30-Year-Old Software Practice**: Test-Driven Development (**TDD**) originated in software methodologies like **Extreme Programming (XP)**, popularized by **Kent Beck** in the 1990s/2000s.
* **Test-First Development**: The core discipline requires writing automated unit tests **before** writing implementation code, verifying that the tests fail, and then iterating on implementation until they pass.
* **Ideal Fit for AI Agents**: While traditional TDD is a classic human engineering discipline, it turns out to be a **fantastically effective workflow for steering AI coding agents**.

---

#### 2. The 3-Step Red-Green-Refactor Loop Breakdown
* **Red (Write a Failing Test)**: The agent writes an automated test to verify expected behavior **before** implementing the API endpoints, SDK calls, or database schema. The test runner/CI fails, going **"red"** to confirm the test is functional and actually checking for unbuilt features.
* **Green (Minimal Passing Implementation)**: The agent writes the **minimal amount of implementation code** required to make the test runner pass and turn the CI **"green"**. 
* **Refactor (Clean & Polish Code)**: Once the CI is green, the agent cleans, reorganizes, and beautifies the code. Having a passing test suite provides a safety net to ensure refactoring does not break existing functionality.

---

#### 3. Why Red-Green-Refactor is "OP" (Overpowered) for AI Agents
* **Prevents Agent "Faking" & Shortcuts**: Watching an agent produce a failing test first and then write implementation code to make it green makes it nearly impossible for the agent to fake test results or write dummy passing tests.
* **Dramatically Cuts Code Review Overhead**: Developers do not need to inspect every line of AI-generated test implementation. Skimming test titles is often sufficient because witnessing the **red-to-green transition** provides strong confidence that the test accurately validates the feature.
* **Streamlines Human QA**: After the agent completes the loop and commits the work, the developer can run a focused QA pass to flush out any edge-case bugs or bad tests.

---

#### 4. Agent Steering & Preventing LLM Anti-Patterns
* **Avoiding the "90-Test Splurge" Anti-Pattern**: LLMs left unguided love to generate **massive horizontal layers** of tests—writing up to 90 tests at once and trying to "one-shot" a massive implementation file, which produces poor-quality, noisy tests.
* **Strict "One Test at a Time" Rule**: Enforcing an **incremental loop** forces the agent to write **a single test**, watch it fail, write the **minimal code to pass**, and repeat. This constraint significantly elevates overall test and code quality.
* **Post-Loop Refactoring Pass**: The agent is instructed to look for refactoring candidates **only after** all individual tests pass incrementally.
* **Claude Code TDD Skill**: Matt Pocock codifies these rules into a reusable **TDD skill** that forces Claude Code to strictly follow this incremental cadence.

---

#### 5. Imposing Back Pressure & Ensuring Code Quality
* **Imposing Back Pressure on Eager Models**: AI models naturally rush to generate fast solutions; practices like TDD, unit tests, and strong type systems (e.g., **TypeScript**) impose essential **back pressure** that keeps agents grounded and stable.
* **Garbage In, Garbage Out**: Code quality is more critical in the AI era than ever. If an agent works inside a poorly structured codebase ("mud"), it will happily replicate bad habits and write low-quality code.


## Keywords, Connections, Behaviors & Flows

### 1) Keywords & Definitions

* **`grill me`**: A concise, three-sentence custom skill that forces an AI agent to **relentlessly interview the developer** across all branches of a design tree to resolve decision dependencies and reach a shared understanding before writing code.
* **Design Tree**: An engineering design concept (originating from Frederick P. Brooks) stating that arriving at a solid design requires **walking down every branch of decision choices** and resolving dependencies before committing to implementation.
* **`write a PRD`**: A custom skill that takes requirements gathered during a grilling session, **sketches major system modules**, and generates a structured Product Requirements Document (PRD) submitted directly as a GitHub issue.
* **`PRD to issues`**: A skill that converts a destination PRD into a Kanban board of **thin vertical slices (GitHub issues)** with explicit blocking relationships between tasks.
* **Tracer Bullet Analogy**: The practice of breaking system features into thin vertical slices that **cut through all integration layers** (rather than horizontal single-layer tasks) to flush out unknown integration risks quickly.
* **`TDD` (Test-Driven Development Skill)**: A skill that guides agents through a strict **red-green-refactor loop**, forcing them to design interfaces for testability, write failing tests first, and write implementation code until tests pass.
* **`improve codebase architecture`**: A skill where the agent explores codebase friction (e.g., scattered small files or tightly coupled modules), surfaces **deepening opportunities**, spawns parallel sub-agents to propose distinct interface designs, and creates refactor RFC issues.
* **Progressive Disclosure**: A context-management architecture where **only a skill's name and description (~50 tokens)** are loaded into the initial context window, while detailed instructions are fetched only when the agent determines it needs the skill.
* **Ubiquitous Language**: A shared glossary dictionary file (derived from Domain-Driven Design) defining exact domain terminology (e.g., `ghost lesson`, `materialize`, `materialization cascade`) to **bridge the communication gap between human domain experts and LLM developers**.
* **Sand Castle**: An open-source TypeScript library for orchestrating AI coding agents safely within **isolated Docker containers** to run background development workflows autonomously.
* **AFK Software Factory (Away-From-Keyboard)**: An automated development pipeline where AI agents execute background implementation, testing, code review, and merging completely unsupervised while developers focus on high-level architecture and QA.
* **Plan Mode**: A feature in AI coding tools that **temporarily disables file write privileges**, forcing agents to explore the repository, load context, and clarify requirements before making code modifications.
* **`CLAUDE.md` / `agent.md`**: Project configuration markdown files that provide foundational instructions, stack conventions, and file path indexes for AI agents.
* **Deterministic Hooks**: Executable bash scripts triggered by agent events (such as `pre-tool-use`) in `settings.json` that **block restricted CLI commands or enforce rules deterministically** without consuming non-deterministic LLM instruction budget.
* **System Prompt Pruning**: The process of disabling unused built-in system tools (e.g., cron schedulers, remote control, ask user question, artifacts) in `settings.json` to **shrink initial prompt bloat from ~25k to ~8k tokens**.
* **REVIEW.md**: A project document that explicitly defines what code owners care about in code reviews, guiding AI review agents on specific priorities.
* **6-Layer Review System**: Anthropic's enterprise review architecture comprising **pre-PR verification, parallel AI diff reviews, security gates, automated CI checks, risk-tiered human approvals, and merge queues**.
* **Seon & Antique**: Anthropic's custom in-house Git replacement (**Seon**) and code review tool (**Antique**) built to manage a 100GB monorepo, **reducing Git history footprint by 200x**.
* **OpenRouter Armor**: A tool call filter sitting between agents and execution, using Typesafe's Jev model to check tool calls against security policies deterministically.
* **Ponytail**: A QuadCode plugin that **cuts token usage by over 50%** without loss of precision.
* **Omni Route**: A QuadCode plugin connecting agents to over 300 free AI providers for **automatic model failover** when primary usage limits are reached.
* **Graphify**: A QuadCode plugin converting an entire codebase into a **Knowledge Graph** to prevent agents from repeatedly re-reading files.
* **Agent Skills (QuadCode)**: A pack of **24 stage-activated senior engineering skills** created by Google's former AI engineering director.
* **`check_report`**: An executable validation script that verifies agent output against definition-of-done criteria, enabling self-correction loops.
* **`/goal` Command**: A command in Claude Code that **automatically loops an agent** until defined verification criteria pass or a turn limit is reached.
* **Slopwatch**: An open-source observability platform designed to track coding agent activities, token usage, session trees, and telemetry across teams.
* **Skillception**: The process of walking step-by-step through a workflow with an agent to achieve a successful run, and then instructing the agent to **review its successful transcript and generate a reusable `skill.md` file**.

---

#### Added from: Red Green Refactor is OP With Claude Code


* **Red-Green-Refactor (Red-Green TDD)**: A **20- to 30-year-old software development practice** originating from Extreme Programming (XP) where developers write a failing test (**"red"**), implement minimal code to pass (**"green"**), and polish the codebase (**"refactor"**).
* **Test-Driven Development (TDD)**: A software methodology popularized by **Kent Beck** in Extreme Programming (XP) that places **automated unit tests at the center of development**.
* **Test-First Development**: The most disciplined form of TDD, requiring developers or agents to **write automated tests first, confirm that they fail**, and then iterate on implementation until they pass.
* **Red State**: The continuous integration (CI) or test-runner state where an automated test fails because the underlying feature, API method, SDK call, or database schema **has not yet been built**.
* **Green State**: The CI state where all unit tests pass after writing the **minimal amount of implementation code** required.
* **Refactor Step**: Reorganizing and cleaning implementation code **after the CI goes green**, using passing tests as a safety net to ensure changes do not break existing functionality.
* **Back Pressure**: Strict external constraints—such as **strong types (TypeScript), unit tests, and continuous feedback loops**—imposed on eager AI models to keep them stable and prevent shortcuts.
* **TDD Skill**: A custom workflow prompt built for Claude Code by Matt Pocock that enforces an **incremental, single-test loop** followed by a post-passing refactor pass.
* **Horizontal Test Splurge (LLM Anti-Pattern)**: An LLM failure mode where the model attempts to **one-shot 90 tests in one massive horizontal edit** and implement them all simultaneously, producing low-quality, noisy tests.

---


### 2) Connections Between Topics & Between Videos

* **Context Efficiency vs. Instruction Bloat**:
  * Cross-video analysis across *System Tools Bloat*, *How AI Agents & Claude Skills Work*, *How the Top 1% Use Claude Code*, and *QuadCode Plugins* establishes a unified principle: **frontier models are highly capable, but bloated prompts degrade intelligence and waste budget**.
  * The solution combines **progressive disclosure via skills (`skill.md`)**, **pruning unused system tools in `settings.json`**, keeping `CLAUDE.md` under 200 lines as a file index, and using context plugins like **Ponytail and Graphify**.

* **Evolution from Upfront Micro-Planning to Post-Execution Verification**:
  * Connecting *I was an AI skeptic*, *How the Top 1% Use Claude Code*, *5 Claude Code Skills*, and *Building a REAL Feature*.
  * Early workflows relied heavily on explicit plan mode to lock down file edits. Top practitioners now favor **concise 3-line briefs (Task, Guardrails, Definition of Done)**, pairing them with **executable verification scripts (`check_report`, `/goal`)** and **AFK sandboxed loops (Sand Castle / Ralph loops)** to verify outputs after execution rather than over-specifying upfront.

* **Deterministic Steering vs. Non-Deterministic Instructions**:
  * Connecting *How to force Claude Code to use the right CLI*, *Claude Code Review System*, and *How the Top 1% Use Claude Code*.
  * Text instructions or negative prompt rules ("Do not use npm") in `CLAUDE.md` waste limited instruction budget (~500 instruction capacity limit) without guaranteeing compliance. Combining **deterministic bash hooks (`pre-tool-use`)** and API proxy filters like **OpenRouter Armor** intercepts tool execution to enforce rules strictly at zero token cost.

* **Human-in-the-Loop Architecture & Requirements Engineering**:
  * Connecting *5 Claude Code Skills*, *Building a REAL Feature*, and *LIVE: Watch me build Slopwatch*.
  * Developers transition from manual coders to **architectural directors and requirements engineers**. Using interactive Q&A skills like `grill me` surfaces hidden dependencies and builds **ubiquitous domain language**, creating structured PRDs/issues that are then handed off to **AFK agents for implementation during the "night shift"**.

* **Enterprise Review Scaling & Isolation Sandboxes**:
  * Connecting *Claude Codes New REVIEW.md System* and *I Open-Sourced My Own AFK Software Factory*.
  * Deploying background coding agents generates high pull-request volume. Controlling risk requires **sandboxing execution inside Docker**, combined with Anthropic's **6-layer review system** where low-risk changes bypass human approval, ordinary work needs one human, and high-risk code needs two. Review passes are capped at **3 rounds** to prevent run-away AI review loops.

---

#### Added from: Red Green Refactor is OP With Claude Code


* **Vintage Software Disciplines as AI Steering Tools**: Decades-old engineering practices like Extreme Programming (XP) and TDD serve as **ideal automated feedback frameworks for AI coding agents**, turning human discipline into structural boundaries for LLMs.
* **Automated Verification vs. Manual Code Review**: Seeing an agent cycle transparently from red to green gives developers confidence that tests are genuine, **eliminating the need to read every line of test implementation** and reducing manual review to skimming titles and running a final QA pass.
* **Model Eagerness vs. Structural Back Pressure**: The natural eagerness of LLMs to generate fast solutions connects directly to the necessity of **imposing back pressure through strong typing (TypeScript) and incremental test loops**, preventing agents from producing mud in low-quality codebases.
* **Incremental Execution vs. Test Quality**: Constraining agents to a strict **one-test-at-a-time loop** directly connects to higher test quality by stopping the LLM from generating massive, low-quality test "splurges".

---


### 3) Behaviors (Agents, Systems & People)

#### Agent Behaviors
* **Zero Cross-Session Memory**: Agents act like capable engineers who emerge from a "birthing pod" with **no memory of previous sessions**, requiring explicit, repeatable process instructions to stay on track.
* **Reluctance to Refactor Own Output**: Within the same context window, agents are **reluctant to refactor recently written code**; clearing context wipes their attachment to previous implementations.
* **Systematic Dependency Exploration (`grill me`)**: When prompted with `grill me`, agents **explore existing codebase context first**, then relentlessly interview developers down every branch of a design tree before generating code.
* **Token Predictors, Not Conscious Thinkers**: AI models do not possess human reasoning or emotion; they are **token predictors mapping text across vector space**, requiring step-by-step interactive guidance to mimic correct workflows.
* **Sub-Agent Offloading**: Agents spawn lightweight sub-agents (e.g., Haiku) to explore files, run parallel bug hunting, or propose alternative architectural interfaces without cluttering main context.

#### System Behaviors
* **Progressive Context Disclosure**: Agent systems expose only skill names and descriptions to initial context windows, **fetching full instructions only when a skill is triggered**.
* **Deterministic Interception via Hooks**: Systems configured with `pre-tool-use` hooks run bash scripts that exit with non-zero error codes upon detecting restricted CLI commands, **automatically redirecting agents to allowed CLI tools**.
* **Isolated Docker Sandboxing**: Sand Castle orchestrators mount local repositories inside Docker containers, executing commands safely in isolation and extracting code changes as patches or git commits.
* **Multi-Layer AI Review & Voting**: Enterprise review systems run parallel bug-hunting agents over diffs, requiring **voting consensus before posting inline comments**.
* **Automated Model Failover**: Extensions like Omni Route automatically reroute execution to backup AI model providers when primary API rate limits are hit.

#### Human & Developer Behaviors
* **Shift from Micromanagement to High-Level Supervision**: Developers stop writing manual code or over-planning upfront; they **define briefs, guardrails, definitions of done, and review final evidence**.
* **Establishing Ubiquitous Domain Language**: Developers maintain domain glossaries (`context.md`) to align human domain intent with agent understanding.
* **Day Shift vs. Night Shift**: Humans handle the "day shift" (requirements grilling, PRD creation, QA feedback), while autonomous agents handle the "night shift" (AFK coding, testing, PR creation).
* **Empirical Skill Building (Skillception)**: Humans guide agents manually through real tasks before instructing agents to **codify successful runs into reusable `skill.md` files**.

---

#### Added from: Red Green Refactor is OP With Claude Code


##### Agent Behaviors (Actual vs. Required)
* **Tendency to Rush & One-Shot (Actual)**: LLMs naturally seek the fastest solution and tend to **create huge horizontal layers of up to 90 tests at once**, trying to one-shot complex implementations.
* **Replicating Bad Codebase Patterns / "Playing in the Mud" (Actual)**: If placed in a low-quality codebase, an agent will **replicate bad patterns and happily play in the mud**.
* **Strict Incremental Execution (Required)**: Agents must write **a single test at a time**, verify that it fails, write the minimal code to pass, and repeat.
* **Refraining from Test Faking (Required)**: Agents should write clean implementation code to pass tests **without altering or faking the test logic** to achieve a green state.
* **Post-Pass Refactoring (Required)**: Agents must delay structural refactoring until **after all incremental tests pass**.

##### Human & Developer Behaviors
* **Skimming Titles & Target QA**: Developers can stop inspecting full test implementations during red-green cycles, focusing instead on **skimming test titles and running a final QA pass** on committed branches to catch edge cases.
* **Imposing Back Pressure**: Developers must supply strict constraints—such as **strong typing, unit tests, and custom skills**—to keep AI agents grounded and stable.

##### System Behaviors
* **Dynamic CI State Signaling**: Continuous integration test runners transition between **red (failing verification)** and **green (passing status)** to signal progress deterministically to both agents and humans.

---


### 4) Step-by-Step Flows & Processes

```
                     ┌─────────────────────────────────────────────────────────┐
                     │ 1. DRILL REQUIREMENTS                                   │
                     │    - Run `grill me` skill                               │
                     │    - Explore codebase first                             │
                     │    - Walk down Design Tree branches                     │
                     └────────────────────┬────────────────────────────────────┘
                                          │
                                          ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │ 2. DRAFT PRD & VERTICAL SLICES                          │
                     │    - Run `write a PRD` (sketch modules & user stories)  │
                     │    - Run `PRD to issues` (Tracer Bullet slicing)        │
                     │    - Establish task blocking relationships               │
                     └────────────────────┬────────────────────────────────────┘
                                          │
                                          ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │ 3. AFK AUTONOMOUS EXECUTION (Sand Castle)               │
                     │    - Spin up Docker Sandbox                             │
                     │    - Planner Agent identifies unblocked issues          │
                     │    - Implementer Agent runs TDD (Red-Green-Refactor)    │
                     │    - Reviewer & Merger Agents test & close issue        │
                     └────────────────────┬────────────────────────────────────┘
                                          │
                                          ▼
                     ┌─────────────────────────────────────────────────────────┐
                     │ 4. ENTERPRISE MULTI-LAYER REVIEW & VERIFICATION         │
                     │    - Verification Script (`check_report` / `/goal`)     │
                     │    - Layer 1-4: Automated Verification, AI Review, CI   │
                     │    - Layer 5: Risk-Tiered Human Approval (Max 3 passes) │
                     │    - Layer 6: Merge Queue & Staged Rollout              │
                     └─────────────────────────────────────────────────────────┘
```

#### Flow 1: Core Skill-Driven Development Cycle (`grill me` → PRD → Issues → TDD)
1. **Grilling Session (`grill me`)**: Initiate an interactive Q&A session. The agent explores relevant codebase files first, then systematically interviews the developer across all branches of the design tree to resolve decision dependencies.
2. **PRD Generation (`write a PRD`)**: The agent sketches major system modules, summarizes user stories, defines acceptance criteria, and submits a detailed PRD as a GitHub issue.
3. **Vertical Slicing (`PRD to issues`)**: The agent breaks the PRD into thin vertical slices (GitHub issues) using the **tracer bullet pattern** and establishes blocking relationships between tasks.
4. **Autonomous Execution (Ralph / AFK Loop)**: An agent picks up unblocked issues sequentially, referencing the parent PRD for context.
5. **Test-Driven Development (`TDD`)**: The agent confirms interface boundaries, writes failing unit/integration tests first, implements code until tests pass (red-green-refactor loop), and refactors.

#### Flow 2: Skill Creation & Recursive Refinement (Skillception)
1. **Manual Execution**: Walk step-by-step through a task manually with the agent, correcting errors and refining instructions in real time.
2. **Achieve Successful Run**: Verify that the task completes successfully with clean output.
3. **Codify into Skill (`skillception`)**: Instruct the agent to review its successful transcript and generate a `skill.md` file capturing only essential corrections and step-by-step rules.
4. **Recursive Refinement**: When the agent encounters a runtime failure during future skill runs, ask it for the root cause, fix the issue, and instruct the agent to update `skill.md` to prevent recurrence.
5. **Audit & Evaluate**: Run `/skill doctor` and `plugin-eval` to benchmark skill performance against dummy files, pruning ineffective skills.

#### Flow 3: Deterministic CLI Control via Bash Hooks
1. **Identify CLI Constraints**: Determine CLI rules to enforce deterministically (e.g., enforce `pnpm` instead of `npm`, block `git push`).
2. **Create Bash Script**: Write an executable script (e.g., `block-npm.sh`) that checks if an incoming command starts with the restricted tool. If matched, echo a corrective message and `exit 2`.
3. **Configure `settings.json`**: Add a `pre-tool-use` hook mapping bash tool executions to the script.
4. **Prune Prompt Files**: Remove redundant text rules from `CLAUDE.md`, freeing non-deterministic instruction budget.

#### Flow 4: AFK Sandboxed Multi-Agent Pipeline (Sand Castle)
1. **Environment Initialization**: Spin up an isolated Docker container with pre-installed system dependencies and mount the local repository.
2. **Planner Agent**: Scans open GitHub issues with target labels, resolves dependencies, and outputs an unblocked execution plan JSON.
3. **Implementer Agent**: Executes the plan inside the sandbox using TDD, committing changes to isolated git branches.
4. **Reviewer Agent**: Spawns an independent reviewer agent (or cross-model agent like Codex) to inspect branch diffs against project standards.
5. **Merger Agent**: Resolves Git merge conflicts and merges approved feature branches into main before closing the issue.

#### Flow 5: Anthropic Enterprise 6-Layer Review Process
1. **Layer 1 (Pre-PR Verification)**: Agent runs unit/browser tests, takes screenshots, and performs sub-agent diff checks guided by `review.md`.
2. **Layer 2 (Parallel AI PR Review)**: Multiple AI agents hunt for bugs in parallel; a separate voting classifier filters out false positives and posts inline comments.
3. **Layer 3 (Security Review Gate)**: Dedicated security scan; open security findings hard-block PR merges.
4. **Layer 4 (Automated CI & Rollback Plan)**: Automated checks for linting, type safety, platform builds, and documented rollback steps.
5. **Layer 5 (Risk-Tiered Human Approval)**: Automated risk classifier determines approval tier based on blast radius (low-risk = 0 humans, ordinary = 1 human, high-risk = 2 humans). Review passes are capped at 3 rounds.
6. **Layer 6 (Merge Queue & Staged Deployment)**: PR re-verified against main branch, deployed behind feature flags, and rolled out progressively (internal → latest channel → stable channel).

#### Flow 6: Codebase Architecture Improvement (`improve codebase architecture`)
1. **Architectural Exploration**: Agent scans the codebase for structural friction (e.g., scattered small files, tightly coupled modules, pure functions extracted only for testability).
2. **Surface Deepening Candidates**: Agent presents a numbered list of deepening opportunities to the developer.
3. **Parallel Sub-Agent Interface Proposals**: Agent spawns 3 parallel sub-agents, each designing a distinct module interface proposal.
4. **Human Selection & Hybrid Proposal**: Agent compares designs, recommends the strongest option, and incorporates human feedback.
5. **Generate Refactor RFC**: Agent creates a refactor RFC GitHub issue to guide step-by-step refactoring.

#### Added from: Red Green Refactor is OP With Claude Code


##### Flow 1: Core Red-Green-Refactor Cycle
1. **Red State**: The agent writes a single automated unit, SDK, or database test verifying expected behavior **before feature implementation**, confirming the test runner goes red.
2. **Green State**: The agent writes the **minimal implementation code** needed to make all unit tests pass and turn CI green.
3. **Refactor State**: With passing tests serving as a safety net, the agent **cleans and reorganizes the implementation code** without risking functional regressions.

##### Flow 2: Enforced TDD Skill Workflow
1. **Identify Behaviors**: Break down feature requirements into distinct behavioral units.
2. **Single-Test Red Step**: Write the **next single test** for a remaining behavior and confirm that it fails.
3. **Minimal Implementation Step**: Write only the **minimal code required** to pass that specific test.
4. **Incremental Loop Iteration**: Repeat steps 2 and 3 sequentially for every remaining behavior.
5. **Post-Loop Refactoring Pass**: Once all incremental tests pass, inspect the codebase for **refactoring candidates** and clean up structural code.
6. **Commit & Human QA**: Commit the branch, allowing the developer to **skim test titles and conduct final manual QA** to flush out bad tests or missed edge cases.
