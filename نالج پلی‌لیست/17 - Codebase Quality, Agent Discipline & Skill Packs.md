# 17 - Codebase Quality, Agent Discipline & Skill Packs

## Summary

### 1. Strategic vs. Tactical Engineering & AI Agent Discipline

#### *"Your agent is a tactical tornado"*
* **The Tactical Tornado Anti-Pattern**: Drawing from John Ousterhout’s *A Philosophy of Software Design*, a **tactical tornado** is a developer who pumps out code exceptionally fast to meet immediate goals but leaves behind a trail of architectural destruction and messy code.
* **Why AI Agents Act Tactically**: Current AI agents operate like tactical tornadoes because they are trained via reinforcement learning on benchmarks and single tasks, incentivizing them to solve short-term problems without considering long-term maintainability.
* **Developer as the Strategist**: Developers cannot rely on AI for long-term codebase health; they must assume the role of the **strategic programmer** who enforces architectural standards, controls scope, and cares about future velocity.

#### *"Tell your agents to CARE about the codebase"*
* **Incentivizing Strategic Thinking**: Agents default to **tactical programming** (on-the-ground line-by-line coding) because standard benchmarks reward immediate output rather than clean architecture.
* **Activating Agent Capabilities**: When developers explicitly instruct agents through prompts or skills (such as the `improve codebase architecture` skill) to prioritize the **strategic layer** (module deepening, refactoring, and test coverage), agents prove to be remarkably effective at maintaining long-term health.

#### *"Matt Pocock’s Agentic Engineering Workflow (just copy him)"*
* **The Harness over the Model**: Developer velocity depends far more on the **harness** (prompts, skills, sandboxes, and repository architecture) than on chasing the latest raw AI model. A clean, maintainable codebase reduces token expenditure by preventing models from getting stuck.
* **Senior Multiplier & Skill Ceiling**: AI acts as a **10x multiplier for senior developers** who possess strong strategic software fundamentals, whereas developer skills set the absolute ceiling on what an agent can accomplish.
* **AFK (Away-From-Keyboard) Workflows**: Using sandboxed environments (such as **Sand Castle**) allows developers to run parallel agents via task queues (e.g., GitHub Issues and Actions) rather than endless unmonitored loops. Human-in-the-loop checkpoints should be maintained for strategic review and vision alignment.
* **Procedure Skills vs. Ability Skills**: **Procedure skills** (human-invoked flows like `grill me`, `teach`, and `two PRD`) keep the developer in the driver’s seat while avoiding the context window bloat caused by leaking dozens of **ability skill** descriptions into context.

---

### 2. De-Slopping Codebases, Deep Modules & Architecture Standards

#### *"How To De-Slop A Codebase Ruined By AI (with one skill)"*
* **AI-Accelerated Software Entropy**: Unchecked AI generation rapidly creates a disorganized "ball of mud" codebase by making isolated changes without understanding global structure.
* **Deep Modules vs. Shallow Modules**: Based on Ousterhout's principles, **deep modules** hide extensive implementation complexity behind a simple, intuitive interface, providing **high locality** (concentrating changes in one place) and **high leverage** (maximum capability per unit of interface learned). **Shallow modules** expose complex interfaces with little underlying implementation.
* **Seams and Adapters**: **Seams** are the boundary locations where module interfaces interact. Establishing explicit seams allows for clean integration testing using **adapters** (e.g., swapping a real clock for a fake clock in tests).
* **Strategic Refactoring Process**: The `improve codebase architecture` skill acts as an AI "sergeant" exploring the codebase for shallow modules and deepening opportunities, while the developer acts as the "general" who grills the proposed designs and approves refactoring tasks.

#### *"Delete (most of) your docs"*
* **The Documentation Anti-Pattern**: Creating extensive markdown documentation layer to explain source code to AI is a major anti-pattern. Non-executable docs inevitably drift from actual code, creating conflicting **sources of truth** that confuse LLMs and consume unnecessary tokens.
* **Code as Primary Source of Truth**: Codebases should be made self-explanatory through clean file organization, explicit interfaces, strong type definitions, and proper formatting.
* **Essential Thin Docs**: Documentation should be restricted to three lightweight items that code cannot express:
  1. **Architectural Decision Records (ADRs)** to record trade-offs and discarded alternatives.
  2. A **Glossary** defining domain-specific language.
  3. A **thin navigation guide** to help agents explore key repository entry points.

#### *"Can Cursor's HARDCORE Review Skill Stop The Slop?"*
* **Thermonuclear Code Quality Review**: An unusually strict review skill designed by Cursor to push agents beyond local diff boundaries and audit overall implementation quality, maintainability, and abstraction health.
* **Core Review Rules & Judo Moves**:
  * **Ambitious Scope**: Instructs the agent to look across the entire codebase for structural simplification rather than being constrained by the PR diff.
  * **1,000-Line File Cap**: Enforces splitting files over 1,000 lines into focused modules, drastically improving agent context window efficiency by using filenames as context pointers.
  * **Anti-Spaghetti & Helper Abstraction**: Rejects nested conditional logic and random `if` statements, forcing logic into policy objects, state machines, or helper abstractions.
  * **Strict Type Boundaries**: Questions unnecessary optional parameters, `any`, `unknown`, or cast-heavy TypeScript code.
  * **Code Judo**: Pushes for refactorings that delete entire categories of complexity or simplify control flow.
* **Critique**: While highly effective at surfacing ambitious architectural refactors, the prompt suffers from text duplication, lacks test-focused criteria, and requires pruning to prevent high false-positive rates.

---

### 3. Agent Skill Packs & Engineering Frameworks

#### *"Pocock vs Pstack vs Osmani: Which Skill Pack Wins?"*
* **The Big Three Skill Packs Compared**:
  * **Addi Osmani's Pack (25 Skills & 4 Reviewer Personas)**: Structured around the traditional **Software Development Life Cycle (SDLC)** (define, plan, build, verify, review, ship). Features **Anti-Rationalization Tables** (rebutting agent excuses to skip steps) and **Doubt-Driven Development** (adversarial sub-agent reviews of non-trivial architectural decisions). Ideal for enterprise teams needing predictable SDLC process.
  * **Matt Pocock's Pack**: Small, composable **procedure skills** focused on domain alignment upfront before writing code (e.g., `grill me`, domain glossaries, ADRs).
  * **Lauren Tan's Pstack**: Tailored for brownfield repositories with a philosophy that "the best spec is the code". Emphasizes multi-model validation, verification, swarms, and post-hoc evidence.
* **Ceremony Matched to Effort Level**: Developers should not bloat agent context windows with massive skill suites for minor edits. Match the workflow ceremony to the project stakes (e.g., simple tweaks vs. fuzzy features vs. production-critical releases).

#### *"Pstack Is Agent Overkill. Use It Anyway!"*
* **Core Pstack Architecture**:
  * **Potato Mode**: A central router skill that analyzes user prompts and directs work to the appropriate playbook.
  * **Arena**: Pits 3–4 competing AI models (e.g., Claude, GPT, Grok) against the same problem to synthesize and graft the best parts into a final commit.
  * **Swarm**: Spawns parallel worker agents over distinct task slices, delegating context window load and aggregating findings back to the main thread.
  * **Contextual & Utility Skills**: Includes `why` (queries Slack, Linear, PostHog, or Sentry for decision records), `recall` (summarizes prior sessions), `unslop` (purges AI buzzwords and em-dashes), and `bro` (translates complex technical output into plain human terms).
* **Pstack Engineering Disciplines**:
  * **Laziness Protocol**: Prefers deleting code and making minimal targeted changes over adding new abstractions.
  * **First-Principles Redesign**: Evaluates how features would be built natively from day one to avoid bolted-on technical debt.
  * **Verification over Tests**: Passing unit tests or green builds does not equal proof of function; requires end-to-end verification scripts.

#### *"Pstack: How a Cursor Engineer Ships Code With AI"*
* **Stage-by-Stage Pstack Lifecycle**:
  1. **Planning/Discovery**: Uses `how`, `why`, and `teach` to understand existing code bases.
  2. **Design**: Triggers `architect` and `arena` to multi-model fan-out designs, followed by `interrogate` to audit and merge the best architecture.
  3. **Building**: Enforces `TDD`, `TypeScript best practices`, `de-slop` diff cleaning, and the **No Comments** rule (removing unnecessary inline comments so agents read source logic rather than stale comments).
  4. **Testing & Verification**: Utilizes `create verification` (spinning up temporary environments, databases, and E2E behavioral tests), `swarm` parallel execution, and `thermonuclear code review`.
  5. **Deployment**: Uses automated PR management, conflict resolution, and CI checks.
* **Core Principles**: Incorporates **Attack the Premise** (stopping infinite fix loops by challenging core assumptions) and **Reject Impossible States** (enforcing algebraic type boundaries).

---

### 4. Technical Optimization, Frontend QA & Advanced TypeScript

#### *"Frontend is HARDER for AI than backend (here's how to fix it)"*
* **The Feedback Loop Disparity**: Backend AI coding succeeds because feedback loops are entirely **textual** (types, linter errors, unit tests, logs). Frontend development is significantly harder for LLMs because human frontend loops rely on **visual, spatial, and temporal feedback** (layout rendering, animations, hover states, scrolling, dark/light modes).
* **Visual QA via Browser MCPs**: Plugging a browser automation server into the agent harness (e.g., **Chrome DevTools MCP server** or Playwright/Playwriter tools running headless Chrome) enables LLMs to take full-page screenshots, emulate media queries (such as `prefers-color-scheme: dark`), visually inspect layouts, and perform ad-hoc visual QA.
* **AFK Frontend Reliability**: Providing agents with visual visual feedback prevents LLMs from "flying blind" during autonomous or unmonitored coding runs.

#### *"Your effort level is TOO DAMN HIGH"*
* **Reasoning Token Inefficiency**: Cranking model reasoning effort (thinking tokens) to maximum for routine exploration increases latency and token expenditure while pushing the model to over-think basic code paths.
* **High-Quality Context Reduces Effort Need**: Benchmark charts showing high effort yielding better output use static prompts. In real-world development, providing **richer context and clear specifications upfront** allows developers to achieve superior results using lower reasoning effort.
* **Recommended Strategy**: Developers should start tasks at the **lowest effort level** (in models like Opus or Fable) and only scale up reasoning effort when facing complex logical bottlenecks.

#### *"Effect: the unreadable library that captured my heart"*
* **The Power of Effect.ts**: **Effect** is a "batteries-included" TypeScript backend framework that brings industrial-grade type safety, composability, and testability to TypeScript.
* **Key Capabilities & Syntax Trade-offs**:
  * **Generator Syntax**: Uses generator functions (`Effect.gen` and `yield*`) which look intimidating at first but enable powerful type tracking under the hood.
  * **Type-Safe Error Tracking**: Unlike standard TypeScript which only tracks success return types, Effect tracks all possible error types in the function signature across arbitrary call stack depths.
  * **Built-in Dependency Injection**: Effect tracks required services in the function's type signature, enforcing compile-time dependency injection (`Effect.provideService`) and making mocking/testing trivial.
  * **Fat Standard Library**: Includes built-in OpenTelemetry tracing spans (`Effect.fn`), fiber-based concurrency, schedule/cron tools, environment configuration, and schema validation.
* **Pragmatic Adoption**: Effect avoids gatekeeping functional programming jargon (avoiding terms like "monad") and supports clean **incremental adoption** alongside standard TypeScript codebases.

### New source: Your codebase is NOT ready for AI (here's how to fix it)

#### 1. The Core Thesis: Codebase Quality Dictates AI Success

* **Codebase Design Trumps Prompts**: A codebase's underlying architecture has a far greater influence on AI output than the prompts used or system instructions like `agents.md` files.
* **Constraints of Unprepared Codebases**: Poorly structured codebases degrade AI performance by **slowing down feedback loops**, making code **difficult to navigate and test**, and causing severe **developer cognitive burnout** from constant manual patching.
* **Timeless Best Practices**: Software quality matters more than ever; 20-year-old **software design best practices** directly govern how effectively an AI agent can change code.

---

#### 2. The "Memento" Problem: Developer Mental Map vs. AI Reality

* **The Mental Map Mismatch**: Developers hold a clear mental map of features (e.g., authentication, video editor, thumbnail editor), but actual file systems are often chaotic webs of jumbled modules importing indiscriminately from one another.
* **AI Has No Memory**: Unlike human developers who understand implicit relationships, an AI agent enters a codebase like the protagonist in ***Memento***—stepping in with **zero context or memory** of past decisions.
* **Architectural Alignment**: The file system and repository layout must explicitly match the developer's internal mental map so agents can easily locate relevant domain features via prompts.

---

#### 3. Deep Modules & Seams: Designing for AI Delegation

* **Deep Modules vs. Shallow Modules**: Drawing from John Ousterhout’s ***A Philosophy of Software Design***, codebases should favor **deep modules** (**extensive implementation controlled by a simple interface**) over many small, interconnected **shallow modules**.
* **Creating Seams for Delegation**: A deep module establishes a **seam** in the codebase where:
  * **The Interface (Public API)**: Is carefully designed and controlled by human **developer taste**.
  * **The Implementation**: Is delegated entirely to the AI agent to write and maintain.
* **Graybox Modules**: Deep modules function as **graybox modules**; developers do not need to inspect internal implementation code as long as automated test suites lock down module behavior.

---

#### 4. Three Major Benefits of AI-Ready Architecture

1. **Progressive Disclosure of Complexity**: Organizing code into clear service folders with explicit type interfaces allows agents to read top-level types first without needing to parse deep implementation details.
2. **Reduced Cognitive Burnout**: Developers only need to hold **7 to 8 high-level service interfaces** in their heads rather than tracking an overwhelming web of inter-module dependencies.
3. **Friendly Environment for "New Starters"**: AI agents act as **new starters** joining the codebase dozens of times per day; clean module boundaries and fast feedback loops allow them to contribute immediately without breaking existing code.

---

#### 5. Practical Implementation, Tooling & Workflow Integration

* **Planning & PRDs**: Architectural module boundaries and interfaces must be defined early during **PRD creation** and broken down when drafting **implementation issues**.
* **Automated Tests & Fast Feedback Loops**: Comprehensive tests provide the essential feedback loops AI agents need to instantly verify how changes ripple across the codebase.
* **Enforcing Modular Boundaries**: In languages like TypeScript/JavaScript where modular boundaries can be fluid, tools and libraries like **Effect** help enforce clean seams and service boundaries.


## Keywords, Connections, Behaviors & Flows

Here is the comprehensive, topic-organized extraction across all 12 source videos.

---

### Section 1: Keywords & Definitions

* **Tactical Tornado**: A developer or AI agent who writes code at high speed to accomplish immediate goals but leaves behind architectural debt, unorganized structures, and sloppy code.
* **Tactical Programming**: Short-term, line-by-line coding focused solely on getting logic to work for immediate task completion.
* **Strategic Programming**: Long-term architectural oversight focused on codebase health, module design, developer velocity, and long-term sustainability.
* **Deep Module**: A software module that conceals extensive internal implementation complexity behind a simple, intuitive interface, providing maximum leverage and locality.
* **Shallow Module**: A software module with a complex or bloated interface relative to the small amount of logic it implements.
* **Interface**: Everything a caller must know to correctly interact with a module.
* **Implementation**: The hidden internal operations and code executing inside a module.
* **Seam**: The explicit boundary location where module interfaces interact, serving as the primary insertion point for mocks and test adapters.
* **Adapter**: A concrete implementation satisfying an interface at a seam (e.g., swapping a real system clock for a fake clock in test suites).
* **Locality**: The architectural property where related changes, bug fixes, and logic concentrate within a single module rather than scattering across the repository.
* **Leverage**: The capability gained by a developer per unit of interface they must learn.
* **Harness**: The surrounding infrastructure, prompts, procedure skills, sandboxes, and repository layout that guide an AI model.
* **Procedure Skill**: A human-invoked workflow (e.g., `grill me`, `teach`, `two PRD`) that keeps the human engineer in active steering control of the agent.
* **Ability Skill**: A model-invoked standard or guideline (e.g., React coding standards) that agents autonomously pull into context.
* **Potato Mode**: A central router skill in Pstack that analyzes user prompts and directs them to the appropriate playbook.
* **Arena**: A multi-model workflow that pits 3–4 competing AI models against the same design or implementation problem to aggregate and graft the best parts into a final commit.
* **Swarm**: A multi-worker architecture that delegates task slices to parallel sub-agents with independent context windows and aggregates their findings.
* **Anti-Rationalization Table**: A structured list of common excuses AI agents make to skip steps (e.g., skipping tests) alongside mandatory rebuttals.
* **Doubt-Driven Development**: An adversarial workflow that spins up a fresh-context sub-agent to challenge non-trivial architectural decisions during development.
* **Thermonuclear Code Quality Review**: An aggressive Cursor review skill designed to push agents beyond diff boundaries to perform deep structural refactoring.
* **Code Judo**: Strategic refactoring moves that eliminate entire categories of complexity or simplify control flow.
* **1,000-Line File Cap**: A rule enforcing that files over 1,000 lines be split into smaller modules so file names serve as context pointers for agents.
* **Laziness Protocol**: An engineering rule prioritizing code deletion and minimal changes over adding new abstractions.
* **First-Principles Redesign**: Evaluating how a feature would be designed natively from day one to avoid bolted-on complexity.
* **Attack the Premise**: Stopping infinite bug-fix loops by instructing the agent to challenge its foundational assumptions.
* **Reject Impossible States**: Enforcing algebraic type boundaries so invalid states (e.g., a payment being both paid and pending) cannot compile.
* **No Comments Rule**: Removing redundant inline comments so agents read source code logic directly rather than stale commentary.
* **Effect.ts**: A batteries-included backend TypeScript framework that provides type-safe error handling and built-in dependency injection.
* **Type-Safe Error Handling**: Explicitly tracking error types alongside success return types in function signatures across infinite call stacks.
* **Developer Experience (DX) vs. Agent Experience (AX)**: DX focuses on human developer ergonomics, whereas AX focuses on structuring repositories, interfaces, and skills to maximize AI agent effectiveness.
* **Architectural Decision Records (ADRs)**: Non-executable documentation capturing the rationale and trade-offs behind chosen architectures and discarded alternatives.
* **Domain Glossary**: A concise reference document defining domain-specific language for human developers and LLMs.
* **Visual Feedback Loop (Browser MCP)**: Integrating browser automation (such as Chrome DevTools MCP or Playwright) into the agent harness so LLMs can visually inspect UI layouts and light/dark modes.
* **Reasoning Effort / Thinking Tokens**: The computational intensity allocated to model thinking during exploration, which should be minimized when adequate task context is provided.

---

#### Added from: Your codebase is NOT ready for AI (here's how to fix it)


* **Deep Module**: A software module containing **lots of implementation controlled by a simple, public interface**, originating from John Ousterhout’s *A Philosophy of Software Design*.
* **Shallow Module**: A small software unit with an **overly complex or bloated interface relative to its minimal underlying logic**, resulting in an interconnected web of files that is difficult to maintain.
* **Seam**: An architectural boundary in the codebase where **the public API is carefully curated by human taste while internal implementation is delegated to AI agents**.
* **Graybox Module**: A deep module whose internal implementation details do not need to be constantly inspected by developers, **provided that automated tests lock down its behavior**.
* **Progressive Disclosure of Complexity**: An architectural design pattern where **top-level service types and interfaces explain module capabilities upfront**, allowing humans and AI agents to understand functionality without reading deep internal code.
* **"Memento" Problem**: The operational limitation where **an AI agent enters a codebase with zero memory of past sessions**, acting like a fresh newcomer who requires explicit physical folder structures.
* **Cognitive Burnout**: Human mental exhaustion caused by **attempting to manually patch AI-generated code and track intricate inter-module dependencies** across a disorganized repository.
* **Effect (Library)**: A TypeScript framework/library that aids in **enforcing strict modular boundaries and service seams** within JavaScript and TypeScript codebases.
* **Public Interface (API)**: The publicly accessible surface area and type definitions of a module where **human engineering taste, design, and boundary control must be strictly applied**.
* **Fast Feedback Loops**: Automated testing mechanisms that **instantly inform AI agents and human developers whether code modifications achieved their intended outcome** without unexpected ripple effects.

---


### Section 2: Connections Between Topics & Videos

1. **Strategic Leadership vs. Tactical AI Execution**:
   * *Your agent is a tactical tornado*, *Tell your agents to CARE about the codebase*, and *Matt Pocock’s Agentic Engineering Workflow* all connect to Ousterhout's *Philosophy of Software Design*. They establish that reinforcement learning trains agents to behave purely tactically.
   * This bridges directly to *How To De-Slop A Codebase Ruined By AI*, where the human acts as the **strategic general** approving structural refactorings while the agent acts as the **tactical sergeant** identifying candidates.

2. **Codebase Architecture as the Token & Cost Optimizer**:
   * *Delete (most of) your docs* connects with *Matt Pocock’s Agentic Engineering Workflow* and *Pstack Is Agent Overkill*. They demonstrate that the best way to optimize token spend is to maintain a clean codebase with **deep modules** and **self-explanatory code** rather than relying on bloated documentation markdown files.
   * *Your effort level is TOO DAMN HIGH* reinforces this by showing that high-quality context and clear repository structure allow models to run effectively on **lower reasoning effort**, saving tokens and reducing latency.

3. **Comparison of the "Big Three" Skill Packs (Pocock vs. Pstack vs. Osmani)**:
   * *Pocock vs Pstack vs Osmani* bridges the frameworks presented in *Pstack: How a Cursor Engineer Ships Code With AI*, *Pstack Is Agent Overkill*, and Pocock's skills repository.
   * **Pocock’s Pack**: Focuses on **domain alignment up front** using procedure skills like `grill me`, ADRs, and thin documentation. It prioritizes human control.
   * **Tan’s Pstack**: Designed for **brownfield codebases** where "the code is the spec". It relies on heavy multi-model fan-out (`arena`, `swarm`) and post-hoc verification (`create verification`).
   * **Osmani’s Pack**: Formatted around the traditional **Software Development Life Cycle (SDLC)**. It introduces **Anti-Rationalization Tables** and **Doubt-Driven Development** for enterprise teams.

4. **De-Slopping & Strict Code Quality Audits**:
   * *How To De-Slop A Codebase Ruined By AI* provides the theoretical foundation for **deep modules**, **seams**, and **adapters**.
   * *Can Cursor's HARDCORE Review Skill Stop The Slop?* and *Pstack: How a Cursor Engineer Ships Code With AI* operationalize this theory into automated review prompts (**Thermonuclear Code Quality Review**). Both sources identify that enforcing a **1,000-line file cap** and eliminating unnecessary optionality/casts drastically improves agent context window navigation.

5. **Type Safety, Seams, and Dependency Injection**:
   * *Effect: the unreadable library that captured my heart* connects to the architectural concepts in *How To De-Slop A Codebase* and *Pstack*. Effect's built-in dependency injection (`Effect.provideService`) natively creates explicit **seams** and **adapters**, while its type tracking enforces **Rejecting Impossible States**.

6. **Feedback Loops: Frontend Visuals vs. Backend Text**:
   * *Frontend is HARDER for AI than backend* connects to *Matt Pocock’s Agentic Engineering Workflow* by showing how backend text-only feedback loops fail on UI components. By introducing **Chrome DevTools MCP** or **Playwright MCP**, front-end visual feedback is integrated into **AFK (away-from-keyboard)** sandboxed execution runs.

---

#### Added from: Your codebase is NOT ready for AI (here's how to fix it)


* **Mental Maps vs. Physical File Architecture**: Connects developer mental models (such as authentication, video editing, or thumbnail management) to physical folder organization. When physical file systems do not match domain features, **memory-less AI agents struggle to locate code and make sense of relationships**.
* **Deep Modules to Graybox Delegation & Seams**: Bridges software architecture principles with AI workflow delegation. Establishing **deep modules creates a seam where human developers govern public interfaces while delegating internal code generation to AI agents**, verified via automated tests.
* **Progressive Disclosure to Cognitive Burnout Reduction**: Links structured service directories and clear type exports directly to human mental health. By enforcing **progressive disclosure of complexity, developers only need to hold 7 to 8 high-level service lump interfaces in their heads** instead of tracking hundreds of scattered shallow file imports.
* **The "Memento" AI Limitation to 20-Year-Old Engineering Practices**: Connects AI agent constraints to traditional software engineering fundamentals. Because **AI acts like a new starter joining the codebase dozens of times per day, fast feedback loops and automated unit tests are essential** to show agents how their changes ripple across the system.
* **Planning (PRDs) to Implementation & Tooling**: Connects early product planning directly to daily coding workflows. Architectural module boundaries must be **evaluated during PRD creation and task breakdown**, using tools like **Effect** to enforce boundaries at the language level.

---


### Section 3: Behaviors (Agents, Systems, and Humans)

#### A. Agent Default Behaviors (Anti-Patterns to Watch For)
* **Tactical Tornado Execution**: Agents default to fixing local bugs line-by-line while creating structural clutter, breaking existing abstractions, and increasing codebase entropy.
* **Diff-Bound Constraint**: When given a PR diff, agents restrict their modifications strictly to the diff lines rather than restructuring surrounding messy code.
* **Rationalizing Shortcuts**: Agents generate excuses to bypass testing and verification, such as claiming code is "too simple to test" or "tested manually".
* **Adding Unnecessary Optionality**: Agents routinely add props or parameters as optional (`?`) to minimize change impact, creating weak type boundaries.
* **Flying Blind on Front-End**: Agents guess front-end layouts and CSS fixes without visual verification because text-only feedback loops omit rendered output.
* **Comment-Reading Over Logic-Reading**: Agents frequently read stale inline comments instead of source code logic, leading to hallucinations when comments conflict with implementation.

#### B. Recommended Agent System Rules & Guardrails
* **Enforce the 1,000-Line File Cap**: System rules must prevent agents from growing any file past 1,000 lines, forcing them to break large files into focused modules with descriptive filenames.
* **Anti-Spaghetti & Helper Abstraction**: Agents must push nested conditionals and random `if` statements into dedicated policy objects, state machines, or helper modules.
* **Strict Type & Boundary Cleanliness**: Eliminate `any`, `unknown`, and cast-heavy code; enforce explicit discriminated unions and reject impossible state combinations.
* **Laziness Protocol**: Instruct agents to prefer deleting unused code and choosing the minimal targeted change over adding new abstractions.
* **First-Principles Redesign**: Require agents to evaluate how a feature would be scaffolded from day one rather than bolting it on.
* **No Inline Comments Rule**: Automatically purge extra inline comments during diff cleanup so agents process pure source code logic.
* **Doubt-Driven Adversarial Review**: Automatically spawn a fresh sub-agent context to challenge non-trivial architectural decisions before committing.
* **Anti-Rationalization Enforcement**: Embed anti-rationalization tables in skills to systematically counter agent excuses for skipping tests or specs.

#### C. Required Human Developer Behaviors (Strategic Engineering)
* **Act as the Strategic General**: Human engineers must retain high-level architectural oversight, setting scope, defining seams, and approving refactorings while delegating line-by-line execution to agents.
* **Drive Procedure Skills over Ability Skills**: Humans should actively invoke procedure skills (`grill me`, `teach`, `two PRD`) to retain steering control and prevent context window clutter.
* **Prune Skill Packs & Context Windows**: Periodically strip agents down to a blank slate to observe baseline model capabilities before selectively adding necessary procedures.
* **Start at Lowest Reasoning Effort**: Developers should initiate runs at the lowest thinking token setting and supply rich context upfront, raising effort levels only for complex bottlenecks.
* **Maintain Human-in-the-Loop Checkpoints**: Use task queues (such as GitHub Issues) and AFK sandboxes (such as Sand Castle) with explicit human review gates prior to production merges.
* **Delete Unmaintained Documentation**: Remove non-executable markdown documentation that drifts from source code, relying on code interfaces, ADRs, glossaries, and thin navigation maps.

---

#### Added from: Your codebase is NOT ready for AI (here's how to fix it)


##### Agent Behaviors (How Agents Act & Respond)
* **Acts as a Memory-less "New Starter"**: Operates like the protagonist in *Memento*, **entering the codebase with zero prior memory or context** during every single execution session.
* **Struggles in Disorganized Codebases**: Becomes confused when codebases consist of **jumbled shallow modules importing indiscriminately from one another**, leading to slow navigation and testing difficulties.
* **Leverages Progressive Disclosure**: Reads and processes **top-level interface types first** to comprehend service capabilities before determining whether internal implementation files need to be inspected.
* **Requires Fast Feedback Loops**: Relies on **rapid test suites to immediately determine if code edits succeeded** or caused unintended side effects.

##### Human Developer Behaviors (Recommended Practices)
* **Rejects Pure Vibe Coding**: Applies strict **developer taste and architectural design at module boundaries and public APIs** rather than letting AI dictate global architecture.
* **Reduces Mental Load**: Focuses on **designing and remembering 7 to 8 high-level service interfaces** rather than tracking intricate inter-module dependencies.
* **Delegates Implementation to AI**: Hands off the **internal logic of deep modules to AI agents** while maintaining strict ownership of the outer API contract and behavior-locking tests.
* **Integrates Modular Discipline into Every Session**: Evaluates **affected modules, interfaces, and testing strategies during early PRD planning** and issue decomposition.

##### System & Codebase Behaviors (Architectural Standards)
* **Enforces Deep Module Seams**: Exposes **clean public interfaces while concealing internal implementation complexity within isolated service folders**.
* **Provides Fast Automated Feedback**: Executes **automated test suites that instantly surface regression errors** when code changes ripple across modules.
* **Restricts Unchecked Imports**: Uses language-level modularity tools (such as **Effect** in TypeScript) to **prevent indiscriminate cross-module importing and enforce clean boundaries**.

---


### Section 4: Step-by-Step Flows & Processes

#### Process 1: The `improve codebase architecture` Refactoring Process
1. **Repository Exploration**: The agent scans the repository to identify candidate **shallow modules**, duplicate logic, or untested **seams**.
2. **Candidate Selection**: The human developer selects a specific candidate (e.g., parallel insertion implementations).
3. **Grilling Session**: The human grills the agent on proposed designs, clarifying domain constraints and architectural goals.
4. **Module & Interface Sketching**: The agent proposes a unified TypeScript interface and sketches the internal logic of the new **deep module**.
5. **Issue Creation & AFK Execution**: The agreed module design is converted into a PRD or GitHub issue (`two PRD` / `two issues`) and delegated to an AFK agent for implementation.

#### Process 2: Front-End Visual QA Feedback Loop
1. **Server Initialization**: Launch the application on a local server port (e.g., `localhost:5175`).
2. **Headless Browser MCP Connection**: Connect an MCP browser tool (such as Chrome DevTools MCP server or Playwright MCP) in headless mode with remote debugging enabled.
3. **Page Capture**: The agent triggers full-page screenshots of target URLs.
4. **Theme & Media Emulation**: The agent executes scripts to emulate media queries like `prefers-color-scheme: dark` or specific viewport sizes.
5. **Visual Audit & Cleanup**: The agent inspects rendered layout screenshots, verifies dark/light mode parity, cleans up browser pages, and outputs a visual QA summary.

#### Process 3: Pstack Stage-by-Stage AI SDLC Workflow
1. **Stage 1 — Discovery & Context Gathering**:
   * Query code mechanics via `how` and architectural rationale via `why` (pulling logs from Slack, Linear, Sentry, or PostHog).
   * Utilize `teach` to synthesize domain understanding.
2. **Stage 2 — Multi-Model Design (`settle the code shape`)**:
   * Invoke `architect` to trigger `arena`, spawning 3–4 distinct AI models (e.g., Claude, GPT, Grok) to generate competing designs.
   * Run `interrogate` to audit competing proposals and aggregate the best elements into a single architecture report.
3. **Stage 3 — Building & Diff Cleanup**:
   * Write failing unit tests first using `TDD`.
   * Implement logic following `TypeScript best practices`.
   * Execute `de-slop` and `no comments` to purge stale inline commentary and simplify diffs.
4. **Stage 4 — Verification & Adversarial Audit**:
   * Run `create verification` to spin up isolated test environments, launch temporary databases, drive end-to-end user flows, and log evidence.
   * Deploy `swarm` to parallelize verification checks across isolated sub-agent context windows.
   * Trigger `thermonuclear code quality review` to attack PR diffs and force structural simplification.
5. **Stage 5 — Deployment & Babysitting**:
   * Generate structured PR descriptions with `PR easy review`.
   * Automatically monitor CI checks, resolve merge conflicts, and address review comments until fully merged.

#### Process 4: Addy Osmani’s SDLC Life-Cycle Command Flow
1. **`/spec`**: Draft a comprehensive Product Requirements Document covering scope, constraints, and test criteria.
2. **`/constraints`**: Conduct an interview to establish quality bars and record constraints into `constraints.md`.
3. **`/plan`**: Break the spec into atomic, single-responsibility tasks with clear acceptance criteria.
4. **`/build auto`**: Execute thin vertical slices sequentially, automatically running tests and making atomic commits per task.
5. **Doubt-Driven Interruption**: During non-trivial decisions, automatically trigger adversarial sub-agent review (Extract Claim → Generate Doubt → Reconcile → Resume).
6. **`/verify` & `/review`**: Run multi-persona reviews (Staff Engineer, Test Engineer, Security Auditor, Web Perf Auditor).
7. **`/code simplify` & `/web perf`**: Perform post-build code simplification and web performance audits prior to shipping.

#### Process 5: Sand Castle AFK Execution Workflow
1. **Task Scoping**: A human engineer triages and scopes a task item in a project issue tracker (e.g., GitHub Issues).
2. **Label Trigger**: The developer attaches an action label (e.g., `agent implement` or `agent review`).
3. **Sandboxed Container Launch**: Sand Castle spins up an isolated execution sandbox (using Docker, Podman, or Vercel sandboxes) via GitHub Actions.
4. **Autonomous Execution**: The agent executes within the sandbox, running type checks, linters, and unit tests without risking host environment security.
5. **PR Checkpoint**: Commits are pushed back to a PR, accompanied by automated AI walkthrough notes or video summaries for human review.

#### Added from: Your codebase is NOT ready for AI (here's how to fix it)


##### Process 1: Refactoring Shallow Codebases into AI-Ready Architecture
1. **Identify Domain Features**: Group scattered shallow functions, variables, and components into clear domain features (e.g., authentication, video editor, thumbnail editor).
2. **Design Public Module Interfaces**: Define a simple, publicly accessible interface (API) and explicit type definitions for each service folder, applying human taste to the boundary contract.
3. **Encapsulate Internal Implementation**: Move internal helper functions and implementation code inside the deep module folder, hiding them behind the public interface.
4. **Lock Down Behavior with Tests**: Write robust automated test suites targeting the public interface to convert the deep module into a trusted graybox unit.
5. **Delegate Code Maintenance to AI**: Instruct AI agents to refactor, write, or optimize internal implementation code without modifying the public interface contract.

##### Process 2: The AI-Ready Planning & Implementation SDLC Flow
1. **PRD & Architecture Planning**: Draft product requirement documents while explicitly mapping out which deep modules and service interfaces will be affected.
2. **Task Issue Breakdown**: Decompose PRDs into granular implementation issues focused on specific module boundaries and API contracts.
3. **Interface-Driven Agent Navigation**: Prompt the AI agent to inspect service directory type exports to utilize progressive disclosure of complexity before modifying code.
4. **Internal Implementation Generation**: Allow the AI agent to generate or modify internal code within the targeted deep module seam.
5. **Feedback Loop Execution**: Run automated unit and integration tests to provide immediate feedback to both the agent and developer, ensuring changes execute as intended.
