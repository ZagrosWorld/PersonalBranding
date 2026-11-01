# 14 - Agentic Coding & AI in the SDLC

## Summary

Here is a detailed, topic-organized summary covering key points, terms, and takeaways across all 12 sources in your notebook.

---

### 1. Rethinking the SDLC & The Productivity Paradox
*Sources: "6 Ways to Enhance Developer Productivity with AI", "AI in the SDLC: Rethinking AI Coding Tools & AI Agents"*

* **The Productivity Paradox**: By 2026, **AI generated 41% of shipped code**, with top AI-integrated organizations recording **16% to 30% productivity gains** and up to **45% improvements in code quality**. However, developers reject **70% of AI code suggestions** due to "almost right, but not quite" outputs. Controlled research (such as METR studies) revealed that developers using AI tools were sometimes **19% to 20% slower** because gains in raw code typing were consumed by fixing AI errors and waiting on fragmented surrounding processes (requirements, QA, ops, pull request reviews).
* **The Delegation Spectrum**:
  * **Over-Delegation**: Handing a model a high-level, ambiguous prompt (e.g., *"build an e-commerce platform"*) introduces dozens of unstated architecture and business decisions. This results in massive generated codebases that require slow human review, collapsing development velocity.
  * **Under-Delegation**: Using AI purely as a syntax generator or function author while humans do 100% of the manual task breakdown limits AI's potential.
* **6 Concrete Ways to Enhance Productivity**:
  1. **Automate the Smart Way**: Extend CI/CD and infrastructure-as-code to linters, automated code reviewers, security scanners, and test generators. Protect saved time from being consumed by extra meetings.
  2. **Design First, Experiment Later**: Spending **5 minutes on upfront design** (flowcharts, schema sketches, markdown lists) saves **3 hours of downstream refactoring**. Use AI to critique designs and surface edge cases, but keep decision-making human.
  3. **Foster the Flow**: Developers maintain **flow state 73% longer with AI assistance**, though baseline flow efficiency sits at only **15–25%**. Guard deep-work blocks by turning off notifications and minimizing meetings.
  4. **Lessen Cognitive Load**: Context switching takes **20 minutes to rebuild mental focus**. Reduce friction using rotated on-call schedules, strict meeting agendas, standardized templates, and AI tools (**Claude Code**, **Cursor**, **GitHub Copilot**, **IBM Bob**) to enforce team style guides automatically.
  5. **Make Room for Growth**: Supported engineers are **73% more motivated**. Use AI to handle boilerplate work so senior developers can focus on human-centric mentoring and teaching code reviews.
  6. **Sharpen Tools of the Trade**: Select modern IDEs and frameworks to remove cumulative friction.
* **Modern SDLC Measurement Frameworks**: Move away from raw lines of code. Combine **DORA metrics** (quantitative: cycle time, deployment frequency, change failure rate) with **SPACE metrics** (qualitative: satisfaction, activity, collaboration, flow) into the **DxCore4 framework** (speed, effectiveness, quality, impact, plus AI utilization and cost). Remember **Goodhart’s Law**: metrics must serve as guides, not targets, to avoid being gamed.

---

### 2. Agentic Planning, Spec-Driven Development & Modern RAD
*Sources: "Agentic Coding + Planning: Why Specs Matter More Than Code", "Claude Code: The Complete AI-Native SDLC Guide", "What Is RAD? Why It Matters in the Age of AI Coding"*

* **The Shift to Intent and Planning**: Because code generation has become cheap and fast, speed is no longer the key differentiator. The critical engineering discipline is **Agentic Planning**—defining intent and business logic explicitly before writing code.
* **Industry Standards for Agentic Planning**:
  * **GitHub Spec Kit**: Popularized the core principle of *"Define what to build before building it"* through gated workflow phases: **Specify \\(\rightarrow\\) Plan \\(\rightarrow\\) Tasks \\(\rightarrow\\) Implement**.
  * **Anthropic’s Claude Code Workflow**: Follows **Explore \\(\rightarrow\\) Plan \\(\rightarrow\\) Implement \\(\rightarrow\\) Commit**. Planning is skipped only for trivial, single-sentence fixes.
  * **`AGENTS.md`**: An open convention adopted across tens of thousands of repositories that serves as a **README for stateless AI agents**. Automatically generated via `/init`, it injects project conventions, stack details, architecture, and test commands into every agent session.
* **The 5-Step Agentic Coding Workflow**:
  1. **Explore (Ask Mode)**: Read-only phase where the agent traces execution paths and explains code without file-editing permissions.
  2. **Plan (Plan Mode)**: The agent surfaces ambiguities by **asking clarifying questions** (e.g., API flag choices, data schema choices) and outputs a written **`PLAN.md` file**. The operational rule is: *"Trust the file, not the chat"*.
  3. **Approve**: The human engineer reviews and approves the markdown plan as a binding contract.
  4. **Execute (Agent Mode)**: Performed in a fresh, clean session for context hygiene. The agent modifies code file-by-file with **human approval required for every diff**.
  5. **Verify**: The agent runs the unit test suite and validates system behavior at runtime.
* **Anthropic’s Artifact Chain & Test-Driven Development (TDD)**:
  * **`INTENT.md`**: Captures the **WHY** (problem statement, user constraints, open questions) gathered via AI grilling/interview skills.
  * **`SPEC.md`**: Converts intent into the **WHAT** (technical requirements, expected behavior).
  * **`PLANNED.md`**: Converts specs into the **HOW** (exact file changes, execution sequence, risks, verification criteria).
  * **TDD Feedback Loop**: AI creates failing unit, component, or end-to-end tests first. The agent cannot report a task as complete until tests, builds, and linting are all green.
* **Rapid Application Development (RAD) in the AI Era**:
  * James Martin’s 1980s/1990s **RAD framework** maps to modern **"vibe coding"**: **Requirements Planning** (prompting) \\(\rightarrow\\) **User Design** (rapid clickable prototyping) \\(\rightarrow\\) **Construction** (AI generating schemas/logic) \\(\rightarrow\\) **Cutover** (production deployment).
  * **The Prototype Catch**: Studies show **~45% of AI-generated code samples contain security weaknesses** or business logic gaps (e.g., missing multi-factor approval rules). **Spec-Driven Development** fixes this by translating prototype discoveries into written specs and automated test cases before production release.

---

### 3. Codebase Awareness, Architecture & Legacy Modernization
*Sources: "How AI Coding Agents Understand Your Codebase & Developer Tools", "What Is Agentic Coding? How AI Agents Modernize Code", "What Is an AI IDE? How AI Is Changing Developer & Coding Tools"*

* **The Codebase Respect Imperative**: A code snippet that runs is not necessarily good code—**good code fits the system**. Naïve AI tools often bypass service layers, duplicate existing helpers, or introduce unnecessary dependencies.
* **Pillars of Context-Aware Agents**:
  * **Repo Awareness**: Fetching relevant context selectively rather than dumping the entire repository into a prompt.
  * **Architectural Context**: Adhering to project rules regarding data boundaries, logging, permissions, and service layers.
  * **Planning Before Patching**: Forcing the AI to explain its reasoning (files checked, existing patterns identified) prior to applying edits.
  * **Agent Boundaries & Manners**: Working on dedicated branches, avoiding sensitive configuration files, running tests safely, and asking for approval ("knocking first").
  * **Ideal Workflow**: **Read first \\(\rightarrow\\) Plan second \\(\rightarrow\\) Patch third \\(\rightarrow\\) Verify fourth \\(\rightarrow\\) Review last**.
* **Legacy Code Modernization**:
  * Developers spend **60% to 70% of their time reading legacy context** ("codebase archaeology") before making changes. Legacy risks stem from buried knowledge, tangled dependencies, framework version gaps (e.g., Java 8 to Java 17), and undocumented external integrations.
  * **5-Step Agentic Modernization Cycle**:
    1. **Analyze Codebase**: AI maps call paths, data dependencies, and execution sequences.
    2. **Identify Safe Boundaries**: AI proposes extraction boundaries for microservices or modular upgrades.
    3. **Generate Test Coverage**: AI constructs regression test suites covering happy paths and edge cases (timeouts, partial failures).
    4. **Developer Review & Approval**: Human engineers validate boundaries and assumptions.
    5. **Side-by-Side Shadowing Execution**: Running legacy and modern services in parallel with identical inputs to catch divergences instantly.
* **The Evolution of AI IDEs**:
  * Modern IDEs integrate editing, build automation, debugging, linting, syntax highlighting, and Git version control into a single environment.
  * **AI IDE Capabilities**: AI operates at the full codebase level rather than the single-file level. It offers background code analysis, context-aware autocomplete, plain-language code drafting, smart refactoring based on repository usage, and automated execution-path debugging.

---

### 4. AI Refactoring, Code Reviews & Continuous Loops
*Sources: "What Is AI Code Refactoring? Agentic AI & Safe Code Changes", "What Is AI Code Review? Fixing Slow PRs & Broken Workflows with AI"*

* **AI Code Refactoring**: Modifying internal structure without changing external behavior to reduce **technical debt** (improving readability, removing duplication, reducing complexity).
  * **Inline Refactoring**: Interactive edits directly inside the IDE working alongside the developer (renaming variables, extracting methods).
  * **Agentic Refactoring**: Autonomous execution across multiple repository files based on a high-level goal (e.g., *"upgrade library X"*).
  * **The Refactoring Loop (Guardrails)**: **Goal \\(\rightarrow\\) Plan \\(\rightarrow\\) Read \\(\rightarrow\\) Search \\(\rightarrow\\) Report \\(\rightarrow\\) Human Approval \\(\rightarrow\\) Code Snapshot \\(\rightarrow\\) Patch \\(\rightarrow\\) Verify (Build/Tests)**.
  * **Deterministic vs. Probabilistic Refactoring**: Rather than relying purely on LLM text guessing, safety-critical tools manipulate **Abstract Syntax Trees (AST)** or **Lossless Semantic Trees (LST)** for deterministic operations like symbol renaming.
  * **Reinforcement Learning (RL)**: Uses test outcomes and developer approvals/rejections as training signals to refine refactoring suggestions over time.
* **AI Code Review**:
  * Addresses slow pull request turnarounds, merge conflict buildup, and inconsistent manual reviews.
  * **Core Technologies**: Combines **Static Code Analysis** (unexecuted syntax/security checks), **Dynamic Application Security Testing (DAST)** (runtime vulnerability scanning), **Rule-Based Linters**, and **LLMs/MCP Server integration** for deep context understanding.
  * **Best Practices**: Define team-specific review SOPs via instruction files (**`REVIEW.md`**), integrate checks directly into IDE/PR workflows, track defect rate metrics, and keep human engineers in the loop for final approval.

---

### 5. Shift-Left Security & Enterprise Workflows
*Sources: "How Developers Secure AI-Generated Code: 5 Security Best Practices", "Prompt to Production: The Future of AI Code Workflows"*

* **Shift-Left Security ("To the Left, to the Left")**: End-of-cycle security reviews fail in high-speed AI development. Security validation must move to the earliest phases of development.
* **5 Security Best Practices for AI Code**:
  1. **Trust the Outcome, Not Just the Generation**: Code that compiles and passes simple checks can still contain permission flaws, data leaks, or dangerous fail-open behaviors. Validate actual runtime outcomes.
  2. **Security Starts During Development**: Automatically run static analysis (SAST), secret scanning, dynamic testing (DAST), and compliance checks while code is being written.
  3. **Validate Dependencies (Software Supply Chain)**: AI frequently introduces third-party packages. Review package reputation, licensing, source integrity, and known vulnerabilities.
  4. **Align Security with Business Intent**: Critical vulnerabilities often stem from misunderstood business intent (e.g., exposing confidential financial data to unauthorized roles) rather than syntax bugs.
  5. **Continuous Post-Release Security**: Maintain ongoing vulnerability detection, continuous dependency patching, and policy verification using modern frontier models.
* **Agent Governance**: Multi-step agents require strict **guardrails, agent identity/accountability, RBAC access limits, and human-in-the-loop oversight** to prevent them from becoming risk amplifiers.
* **Prompt to Production**:
  * Modern software engineering is shifting from *prompt-to-code* to **prompt-to-production**.
  * The value of AI lies in its ability to **coordinate multi-domain workflows** across code, infrastructure-as-code, tests, dependencies, security scans, CI/CD pipelines, and documentation.
  * **The Verification Bottleneck**: When AI updates 500 files across multiple repositories, manual human review becomes impossible. Agents must generate concrete **evidence** (impact analyses, test logs, explicit diff explanations) to build developer trust.
  * **Developer Skill Shift**: Prioritized skills move from syntax typing toward **upfront planning, architecture, governance, and engineering judgment**.

### New source: Spec-Driven Development: AI Assisted Coding Explained

#### **1. The Paradigm Shift in Software Engineering**
* **The New Core Challenge**: Software development is undergoing a fundamental shift where **writing and reviewing code is no longer the hardest part** of building applications.
* **Conveying Intent to LLMs**: The primary skill for modern software and AI engineers has become **knowing how to effectively convey what you want to build to a Large Language Model (LLM)**.
* **Spec-Driven Development (SDD)**: This discipline has emerged as an essential methodology to bridge human intent with AI execution.

---

#### **2. Vibe Coding vs. Spec-Driven Development**
* **Vibe Coding Definition**: The common technique where a developer starts with an **initial prompt requesting specific application functionality** in a programming language like Java or Python.
* **Iterative Prompt Editing**: The LLM generates boilerplate code based on its training, and the developer iteratively edits prompts back and forth until reaching a **desired state of implementation**.
* **Strengths of Vibe Coding**: Vibe coding is **fantastic for rapid testing, prototyping, and quick on-the-fly edits**.
* **Limitations & Unpredictability**: Because vibe coding relies on prompt guessing, **100 different attempts can produce 100 different implementation results**, leading to developer frustration. Iterating back and forth can sometimes take longer than writing the code manually.
* **Bypassing the SDLC**: Vibe coding **skips the traditional Software Development Lifecycle (SDLC)**—which normally progresses from planning and design (using a Product Requirements Document / PRD) to feature implementation, testing/QA, deployment (dev \\(\rightarrow\\) staging \\(\rightarrow\\) production), and long-term maintenance.

---

#### **3. Core Principles of Spec-Driven Development (SDD)**
* **SDLC Integration**: Spec-driven development embeds **traditional SDLC principles directly into AI-generated software workflows**.
* **Behavior & Constraint Prompting**: Instead of prompting for a specific code implementation, the developer prompts the **desired system behaviors and constraints upfront**.
* **Specification as a Contract**: The specification acts as a binding **contract** to establish the primary **requirements**.
* **Hierarchy of Requirements**: Requirements govern all downstream tasks, including **code generation, automated testing, documentation, and verification**.
* **Gated Approval & Design Phase**:
  1. The developer reviews and approves the requirements specification before any code is generated.
  2. Upon approval, requirements are converted into a **design document** containing explicit implementation to-dos.
  3. Developers can edit implementation choices in the design phase, avoiding LLM guessing.
  4. Once the design is approved, the AI agent executes the actual feature implementation.

---

#### **4. Flipping TDD and BDD on Their Head**
* **Evolution of Development Paradigms**:
  * **Traditional Development**: Began with **writing code first**, followed later by writing documentation based on intuition.
  * **Test-Driven Development (TDD)**: Started by writing **tests first** to define expected behavior, then writing code to pass those tests.
  * **Spec-Driven Development**: Takes this evolution further by establishing **specifications \\(\rightarrow\\) design documents & requirements \\(\rightarrow\\) code implementation**.
* **TDD and BDD on Steroids**: SDD operates as **Test-Driven Development (TDD) and Behavior-Driven Development (BDD) on steroids**.
* **The Primary Artifact**: The **written spec becomes the primary artifact** that drives all downstream implementation, testing, and documentation tasks.

---

#### **5. Practical Case Study: User Authentication Endpoint**
* **Vibe Coding Approach**: Prompting the LLM to *"build a `/login` page for authentication"* leaves the model with **up to 30 different potential implementation paths**, requiring extensive back-and-forth prompt tweaks.
* **Spec-Driven Approach**:
  1. **Define Feature Scope**: Formally specify a new feature named **User Authentication** targeted at endpoint **`POST /login`**.
  2. **Define Input Constraints**: Explicitly require two variables: **`user`** and **`pass`**.
  3. **Define Error Handling**: Specify explicit **failure codes/fallbacks** if required inputs (like username) are missing.
  4. **Define Test Cases Upfront**: Specify test rules, such as expecting a **`200` HTTP status code for valid credentials**.
* **Eliminating Ambiguity**: By defining specs upfront, developers **eliminate ambiguity for coding agents**, providing a clear lineage for why specific technical decisions were made.


## Keywords, Connections, Behaviors & Flows

Here is the complete, detailed breakdown extracted across all 12 video sources in your notebook, organized into the four requested sections.

---

### 1. Keywords & Definitions

* **Productivity Paradox**: The contradiction in modern engineering where AI generates massive volumes of code (e.g., **41% of shipped code in 2026**), yet developers reject **70% of AI suggestions** and controlled studies show developers taking up to **19% to 20% longer** due to cleaning up "almost right, but not quite" code and waiting on fragmented surrounding processes.
* **Delegation Spectrum**: The operational balance between **Over-Delegation** (handing high-level, ambiguous prompts to AI, causing massive generated codebases that stall in human code review) [22–24] and **Under-Delegation** (humans performing 100% of manual architecture and task breakdown while using AI strictly for small syntax generation).
* **Flow State (Deep Work)**: An uninterrupted state of mental focus where developer efficiency peaks. AI assistance can extend flow state duration by **73%**, though baseline flow efficiency sits at only **15–25%** of the workday due to interruptions.
* **Context Switching**: The fragmentation of mental focus caused by unplanned meetings, pings, and got-a-sec interruptions, requiring **20 minutes to rebuild focus** per disruption.
* **DORA Metrics**: Quantitative software performance metrics tracking **Cycle Time, Deployment Frequency, and Change Failure Rate**.
* **SPACE Metrics**: Qualitative software engineering metrics measuring **Satisfaction, Performance, Activity, Collaboration, and Flow**.
* **DxCore4 Framework**: A unified software measurement framework combining DORA and SPACE into four core pillars (**Speed, Effectiveness, Quality, and Impact**), while integrating AI-specific dimensions like **utilization, impact, and cost**.
* **Goodhart’s Law**: The principle stating that **when a metric becomes a target, it ceases to be a good metric**, as smart, motivated individuals game the metric rather than delivering real value.
* **Agentic Planning**: The engineering discipline of **defining intent, architectural rules, and technical requirements in written specification documents before writing any code**.
* **Spec-Driven Development (SDD)**: A software development framework where intent and business rules are formally documented in persistent specifications (`SPEC.md`), which serve as an authoritative contract that agents follow and test suites enforce.
* **`AGENTS.md`**: An open-source repository convention (adopted by over 60,000 projects) that acts as a **README for stateless AI agents**, automatically introducing project stack, architecture, test commands, and style guidelines upon session initialization.
* **Artifact Chain (`INTENT.md`, `SPEC.md`, `PLANNED.md`)**: A sequential documentation hierarchy used in AI-native development to capture the **WHY** (`INTENT.md`), the **WHAT** (`SPEC.md`), and the **HOW** (`PLANNED.md`).
* **Rapid Application Development (RAD)**: A 1990s methodology created by James Martin that prioritizes **lightweight requirements, rapid clickable prototyping, and iterative user feedback** over rigid upfront planning, serving as the historical framework for modern "vibe coding" [169–174].
* **Vibe Coding**: Modern prompt-driven software creation where users describe application ideas in natural language to instantly generate functional prototypes.
* **Repo Awareness**: The capability of an AI coding agent to selectively retrieve and understand relevant code paths, shared utilities, and API contracts across a project rather than blindly dumping entire repositories into context windows.
* **Architectural Context**: The set of project-specific rules governing service boundaries, logging layers, database permissions, data ownership, and dependency constraints.
* **Legacy Code Archaeology**: The wasteful developer practice of spending **60% to 70% of working hours trying to comprehend existing legacy systems** and buried architectural decisions before making changes.
* **AI Code Refactoring**: Using large language models to clean up internal software structure without altering external application behavior to pay down technical debt.
  * **Inline Refactoring**: Local refactoring executed interactively inside an IDE alongside a developer (e.g., renaming variables, extracting methods).
  * **Agentic Refactoring**: Autonomous, multi-file refactoring executed across an entire codebase based on a high-level goal.
* **Abstract Syntax Tree (AST) / Lossless Semantic Tree (LST)**: Structured, tree-based code representations used by refactoring tools to perform **deterministic operations** (such as symbol renames) without relying on probabilistic text guessing.
* **AI Code Review**: Automated software evaluation combining static analysis, dynamic security testing, linters, and LLMs to detect bugs, security vulnerabilities, and style drift prior to human PR approval.
* **Static Code Analysis (SAST)**: Reviewing source code prior to execution to detect syntax errors, formatting inconsistencies, and known security risks.
* **Dynamic Application Security Testing (DAST)**: Scanning software while it is running by sending simulated attack inputs to uncover runtime vulnerabilities and performance bottlenecks.
* **Shift-Left Security**: The practice of moving security validation, dependency scanning, secret checks, and policy enforcement to the **earliest stages of development** rather than treating security as an end-of-cycle gate.
* **Software Supply Chain Risk**: Security vulnerabilities introduced through third-party packages, libraries, and external service dependencies added during AI code generation [101–103].
* **Prompt to Production**: Shifting software development beyond simple *prompt-to-code* by using AI to coordinate multi-domain delivery workflows including infrastructure-as-code, CI/CD pipelines, dependency checks, and automated verification.
* **AI IDE (Integrated Development Environment)**: A software development environment combining editors, compilers, debuggers, version control, and codebase-aware AI models to execute background analysis and multi-file code generation.

---

#### Added from: Spec-Driven Development: AI Assisted Coding Explained

Here is the detailed extraction from your selected source (**"Spec-Driven Development: AI Assisted Coding Explained"**), organized into the four requested sections.

---


* **Spec-Driven Development (SDD / Spec Coding)**: An **AI-assisted coding methodology** where human intent, system behaviors, and constraints are defined in a specification upfront, establishing a **binding contract** and **primary artifact** that governs all downstream implementation, testing, verification, and documentation.
* **Vibe Coding**: A common **trial-and-error AI coding technique** where a developer starts with an initial prompt describing an application and iteratively edits prompts back and forth with an LLM until reaching a desired implementation state [2–4].
* **Software Development Lifecycle (SDLC)**: The traditional **software delivery framework** that moves sequentially through planning and design using project requirements, feature implementation, testing/QA, staged deployment (dev to staging to production), and long-term maintenance.
* **Product Requirements Document (PRD)**: A **planning and design document** used in the traditional SDLC to define specific project requirements before code construction begins.
* **Test-Driven Development (TDD)**: A development methodology where engineers start by **writing tests** defining expected application behavior before writing the corresponding application code.
* **Behavior-Driven Development (BDD)**: A development paradigm focused on **defining application behavior**, which SDD builds upon alongside TDD to govern AI execution.
* **Primary Artifact**: The **written specification in SDD** that acts as the central contract driving all downstream code generation, test cases, verification, and documentation.
* **Prompt Editing**: The **iterative refining loop** in vibe coding where a developer manually tweaks prompts after an LLM generates initial code that misses the desired implementation.
* **Boilerplate Code**: Initial **code generated by an LLM** based on training data and an initial prompt, serving as a baseline for quick testing and experimentation.

---


### 2. Connections Between Topics & Videos

* **The Productivity Paradox & SDLC Bottlenecks (*6 Ways to Enhance Developer Productivity* \\(\leftrightarrow\\) *AI in the SDLC*)**:
  * Both sources demonstrate why simply speeding up code typing fails to produce organizational velocity gains. *6 Ways* notes that developers spend extra time fixing incorrect AI outputs, while *AI in the SDLC* shows that accelerating the "coding" box gets absorbed by waiting bottlenecks across product requirements, QA testing, and operations [20–22].
* **Spec-Driven Development as the Bridge from Vibe Coding to Enterprise Production (*Agentic Coding + Planning* \\(\leftrightarrow\\) *Claude Code* \\(\leftrightarrow\\) *What Is RAD?*)**:
  * *What Is RAD?* connects 1990s prototyping to modern "vibe coding," warning that clickable prototypes generated from prompts often contain **hidden security loopholes (~45% of AI samples contain security weaknesses)** such as missing self-approval checks.
  * *Agentic Coding + Planning* and *Claude Code* solve this by enforcing **Agentic Planning**—translating prototype discoveries into written contracts (`SPEC.md`) and gated phases before code reaches production.
* **Architectural Boundaries & Modernization (*How AI Coding Agents Understand Your Codebase* \\(\leftrightarrow\\) *What Is Agentic Coding?* \\(\leftrightarrow\\) *What Is an AI IDE?*)**:
  * *How AI Coding Agents Understand Your Codebase* warns that naive AI tools bypass service layers and duplicate existing helpers [83–85].
  * *What Is Agentic Coding?* shows how agentic mapping solves this for legacy Java modernization (e.g., upgrading Java 8 to 17) by extracting hidden dependencies, generating test coverage, and running shadow side-by-side execution.
  * *What Is an AI IDE?* demonstrates how modern IDE tools supply continuous codebase context and class hierarchy visualization to enforce these architectural rules automatically.
* **Verification & Continuous Guardrails (*AI Code Refactoring* \\(\leftrightarrow\\) *Shift-Left Security* \\(\leftrightarrow\\) *Prompt to Production* \\(\leftrightarrow\\) *AI Code Review*)**:
  * *Prompt to Production* highlights the **Verification Bottleneck**: when AI modifies 500+ files in minutes, humans cannot manually review every line, requiring agents to produce verifiable evidence (impact analysis, test logs).
  * *AI Code Refactoring* details the closed loop (Plan \\(\rightarrow\\) Read \\(\rightarrow\\) Search \\(\rightarrow\\) Report \\(\rightarrow\\) Approve \\(\rightarrow\\) Snapshot \\(\rightarrow\\) Patch \\(\rightarrow\\) Verify) and AST/LST tree processing to guarantee safe code edits [130–137].
  * *Shift-Left Security* and *AI Code Review* embed SAST, DAST, secret scanning, and instruction files (`REVIEW.md`) directly into CI/CD pipelines to validate runtime outcomes continuously.

---

#### Added from: Spec-Driven Development: AI Assisted Coding Explained


* **Vibe Coding vs. Traditional SDLC**: **Vibe coding skips the traditional SDLC**—such as PRD planning, structured QA testing, and staged deployments—in favor of rapid, unconstrained trial-and-error prompting.
* **SDD as the SDLC Bridge for AI**: **Spec-driven development incorporates core SDLC components into AI-generated software development**, bringing structured planning, requirements approval, and design phases to LLM workflows.
* **Flipping Traditional Development, TDD, and BDD**:
  * **Traditional Development**: Moves from **writing code first** to adding **documentation second** based on developer intuition.
  * **Test-Driven Development (TDD)**: Moves from **writing tests first** to writing **code second**.
  * **Spec-Driven Development (SDD)**: Flips these workflows on their head by establishing **specifications (behaviors & constraints) \\(\rightarrow\\) design documents & requirements \\(\rightarrow\\) code implementation**, acting as **TDD and BDD on steroids**.
* **Primary Artifact Connection**: Establishing the specification as the **primary artifact** connects requirement planning directly to AI code execution and test generation, **eliminating LLM guessing and output ambiguity**.

---


### 3. Behaviors (How Agents, Systems, or People Behave or Should Behave)

#### A. Developer & Human Behaviors
* **Design First, Type Third**: Developers should spend **5 minutes on upfront design** (flowcharts, schema sketches, markdown lists) before typing code, saving **3 hours of downstream refactoring**.
* **Avoid Over- and Under-Delegation**: Developers must avoid handing vague, high-level prompts to models without specifications, while also avoiding using AI strictly for minor syntax generation.
* **Protect Deep Work & Guard Flow State**: Developers must turn off notifications and decline fragmented micro-syncs during focus blocks; managers must respect "heads-down" time.
* **Shift Focus to Intent & Engineering Judgment**: Developers must transition from manual syntax typists into system architects, intent authors, trade-off evaluators, and outcome verifiers.
* **Knock First / Maintain Approval Gates**: Developers must review proposed file diffs, approve plan documents (`PLAN.md`), authorize refactoring reports, and approve production deployments.

#### B. Agent & System Behaviors
* **Surface Ambiguities & Ask Clarifying Questions**: Agents must stop and ask developers structured questions regarding API choices, schema options, and data boundaries before writing plans or code.
* **Operate in Read-Only Mode First**: Agents must explore codebases in safe, read-only modes (`ask mode`) to trace call paths and data structures without file-editing privileges.
* **Respect Codebase Architecture**: Agents must route database queries through established service layers, adhere to logging and permission rules, and reuse existing project utilities rather than importing redundant dependencies.
* **Persist Plans in Documents**: Agents must save plans to persistent repository files (`PLAN.md`, `INTENT.md`) rather than leaving logic in ephemeral chat scrollback ("Trust the file, not the chat").
* **Execute Self-Correcting Feedback Loops**: Agents must run unit tests, linters, and build commands post-implementation, automatically diagnosing and fixing failures before reporting work as complete.
* **Generate Verifiable Evidence**: Agents must provide impact analyses, test execution logs, and clear diff summaries to prove system correctness when performing multi-file updates.

#### C. Security & Governance Behaviors
* **Shift-Left Security Validation**: Systems must run static analysis, secret scanning, DAST, and compliance checks automatically during code generation rather than post-development.
* **Audit Software Supply Chains**: Systems must evaluate package reputation, licensing, source integrity, and known vulnerabilities for all third-party libraries introduced by AI.
* **Fail Safe by Default**: Security logic must ensure applications fail in a safe, restricted state rather than an open, permissive condition.
* **Enforce Agent Identity & Access Controls**: Multi-step agents must be bound by role-based access control (RBAC), specific API guardrails, unique identity logging, and human-in-the-loop oversight.

---

#### Added from: Spec-Driven Development: AI Assisted Coding Explained


##### **A. Developer & Human Behaviors**
* **Prompting Behaviors over Code Details**: Developers should **prompt desired system behaviors and constraints** upfront rather than requesting specific code implementations directly.
* **Enforcing Gated Approvals**: Developers must **review and explicitly approve requirements specifications** before authorizing conversion into design documents.
* **Modifying Implementation Plans**: Developers should **edit the design document to specify implementation details** before any code is generated, preventing the LLM from making unguided choices.
* **Using Vibe Coding Strategically**: Developers should **reserve vibe coding for rapid testing, prototyping, and quick on-the-fly edits**, while avoiding it for complex applications where prompt guessing causes frustration.

##### **B. AI Agent & LLM Behaviors**
* **Unpredictable Guessing in Vibe Coding**: Without explicit specs, LLMs **guess solutions based on training data**, which can yield **100 different implementation results across 100 tries** for the same prompt.
* **Operating Under a Requirements Contract**: In SDD, the AI agent **treats the approved requirements specification as a binding hierarchy** to guide code writing, test generation, documentation, and verification.
* **Executing Post-Approval Implementation**: The AI model **waits until the human approves the design document** before generating feature code or running verification routines.

---


### 4. Step-by-Step Flows & Processes

#### Process 1: The 5-Step Agentic Coding Workflow (Spec Kit / Claude Code / IBM Bob) [37–56]
1. **Onboarding (`/init`)**: The agent scans the repository and auto-generates `AGENTS.md`, declaring tech stack, test commands, folder architecture, and coding conventions.
2. **Explore (Ask Mode)**: Read-only phase where the agent traces execution paths and explains code behavior without file-editing permissions.
3. **Plan (Plan Mode)**: The agent surfaces ambiguities by asking clarifying design questions (e.g., API flag options, table structures) and outputs a written `PLAN.md` file [46–50].
4. **Approve**: The human developer reviews, edits, and explicitly approves `PLAN.md` as a binding contract.
5. **Execute (Agent Mode) & Verify**: Performed in a fresh session for context hygiene. The agent modifies files diff-by-diff (requiring human approval per edit), runs test suites, and validates runtime behavior [53–56].

#### Process 2: Anthropic’s Artifact Chain & Test-Driven Development (TDD) [61–70]
1. **Phase 1: Intent Gathering (`INTENT.md`)**: The agent uses grooming/interview skills to grill the developer on problem statements, constraints, user impacts, and open questions [61–63].
2. **Phase 2: Specification (`SPEC.md`)**: Converts intent (the WHY) into explicit technical requirements and expected system behavior (the WHAT).
3. **Phase 3: Implementation Planning (`PLANNED.md`)**: Converts specs into explicit task lists detailing exact file changes, execution sequence, risks, and proof criteria.
4. **Phase 4: TDD Loop**: The agent creates failing unit/component tests first. The agent is prohibited from marking a task as "done" until tests, builds, and linting pass completely.

#### Process 3: The 3-Tier Automated Testing Framework [72–74]
1. **Layer 1: Functional / Unit Tests**: Employs frameworks like Jest or Vitest to test isolated functions, endpoint calls, and backend computations.
2. **Layer 2: Component Tests**: Employs React Testing Library to test UI buttons, forms, and interactive display components.
3. **Layer 3: End-to-End (E2E) Tests**: Employs Cypress or Playwright to simulate full multi-page user journeys and end-to-end workflows.

#### Process 4: The Closed-Loop Agentic Refactoring Process [130–136]
1. **Goal Setting**: The human developer provides a high-level goal (e.g., *"Upgrade library X"* or *"Reduce module complexity"*).
2. **Plan**: The agent formulates an ordered list of required structural changes.
3. **Read**: The agent opens target files and maps internal functions, classes, and structures.
4. **Search**: The agent searches the entire codebase and external dependencies for related calls and usages.
5. **Report**: The agent generates a prioritized findings report detailing explicit risks and recommended fixes.
6. **Human Approval**: The developer selects and approves which findings the agent is authorized to fix.
7. **Snapshot**: The agent creates a code baseline snapshot to allow instant rollback.
8. **Patch**: The agent applies code edits (using deterministic AST/LST tree manipulations where appropriate).
9. **Verify**: The agent executes build commands and unit tests, displaying line-by-line diffs against the initial snapshot.

#### Process 5: The 5-Step Agentic Legacy Modernization Cycle [161–166]
1. **Analyze Codebase**: AI scans legacy code to map hidden call paths, data dependencies, and unwritten execution sequences.
2. **Identify Safe Boundaries**: AI proposes extraction boundaries for modern services, flagging shared databases and hidden coupling.
3. **Generate Test Coverage**: AI constructs comprehensive regression test suites covering happy paths, network timeouts, and partial failure states prior to code modifications.
4. **Developer Review & Approval**: Human engineers inspect proposed boundaries, validate assumptions, and approve each step.
5. **Side-by-Side Shadowing Execution**: Legacy and modernized services run in parallel with identical inputs, with AI flagging any output divergences instantly before full release.

#### Process 6: The RAD-to-AI SDLC Prototyping Cycle [170–173, 182, 183]
1. **Requirements Planning**: Natural language prompting defines core problems, users, approval rules, and constraints.
2. **User Design / Prototyping**: AI generates a working, clickable application prototype for immediate user testing.
3. **Spec Extraction & Construction**: Prototyping findings are captured in formal specs (`SPEC.md`) containing security rules and test suites.
4. **Cutover & Verified Deployment**: The prototype is deployed to production only after code passes all automated tests and security specifications.

#### Process 7: Continuous Integration & Post-Deployment Feedback Loop [76, 79–82]
1. **Pre-Deployment / CI**: Headless agents analyze build failure logs, author patches, submit pull requests, and verify fixes via automated CI pipelines.
2. **PR Review & Safety Hooks**: Automated reviewers tag pull requests using `REVIEW.md` instructions; pre-merge safety hooks block risky operations (e.g., dropping database tables or committing credentials) [76–79].
3. **Post-Deployment Monitoring**: Autonomous tools monitor runtime telemetry (DataDog, Sentry); if a release degrades performance, agents trigger rollbacks, author fix PRs, and re-enter the SDLC loop [80–82].

#### Added from: Spec-Driven Development: AI Assisted Coding Explained


##### **Process 1: The Vibe Coding Workflow** [2–4]
1. **Initial Prompting**: The developer writes an initial prompt requesting an application with specific functionality in a designated language like Java or Python.
2. **Boilerplate Code Generation**: The LLM generates initial boilerplate code based on its training.
3. **Prompt Editing Loop**: The developer inspects the code, edits the prompt to request adjustments or specific libraries, and resends it to the model.
4. **Iterative Refinement**: The developer and LLM iterate back and forth over multiple tries until reaching the desired state of implementation.

##### **Process 2: The Traditional Software Development Lifecycle (SDLC)**
1. **Planning & Design**: Project requirements and constraints are formally established using a **Product Requirements Document (PRD)**.
2. **Feature Implementation**: Developers write application features based on the PRD.
3. **Testing & QA**: The code undergoes functional testing and quality assurance checks.
4. **Staged Deployment**: The application is deployed across environments from **dev \\(\rightarrow\\) staging \\(\rightarrow\\) production**.
5. **Maintenance**: Ongoing support and long-term maintenance of the project.

##### **Process 3: The Spec-Driven Development (SDD) Workflow** [7–9]
1. **Behavior & Constraint Prompting**: The developer prompts the LLM with the desired **system behaviors, rules, and constraints** rather than code implementation details.
2. **Requirements Contract Creation**: The LLM generates a **requirements specification** that serves as a binding contract for the project.
3. **Human Approval Gate 1**: The developer reviews and approves the requirements specification (or edits it if changes are needed).
4. **Design Document Conversion**: The approved requirements are converted into a **design document containing explicit implementation to-dos**.
5. **Human Approval Gate 2**: The developer reviews and approves the design plan and implementation details.
6. **AI Agent Code Execution & Verification**: The AI agent generates feature code, executes tests, creates documentation, and performs verification against the approved design.

##### **Process 4: Practical Case Study – User Authentication Endpoint (`POST /login`)** [13–15]
1. **Define Feature Scope**: Establish a new feature specification for **User Authentication** targeted at endpoint **`POST /login`**.
2. **Define Parameter Constraints**: Formally specify that the endpoint accepts two variables: **`user`** and **`pass`**.
3. **Define Error Fallbacks**: Specify explicit **failure codes and fallback behaviors** if required inputs (such as username) are missing.
4. **Specify Test Cases Upfront**: Define test rules prior to implementation, such as expecting a **`200` HTTP status code for valid credentials**.
5. **AI Execution**: The AI agent builds the endpoint and generates corresponding test cases without implementation ambiguity.
