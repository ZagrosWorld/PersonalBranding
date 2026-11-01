# 24 - Agentic Engineering & Shipping with AI Agents

**Notebook:** https://notebook.google.com/notebook/591ce22a-85b5-4119-a049-192a2f1ad1cd

## Videos
Sources (titles as shown in NotebookLM):
- Fixing the PR Bottleneck — Matt Pocock, AIHero
- How I Shipped 2000 PRs Last Month — Trusting AI Agents | Lauren Tan
- LIVE: Poteto (creator of pstack) on shipping 1,000…
- LIVE: Uncle Bob on Software Fundamentals…

URLs:
- https://www.youtube.com/watch?v=zcLPGC-tvgk
- https://www.youtube.com/watch?v=MN9dGgmLyso
- https://www.youtube.com/watch?v=LlgiOCmFG_w
- https://www.youtube.com/watch?v=NjoZoUm85x0

## Summary

### 1. **"Fixing the PR Bottleneck" — Matt Pocock (AIHero)**

* **The AI-Driven PR Bottleneck**: While organizations have historically struggled with unreviewed pull requests, the rise of AI coding agents has dramatically increased PR volume, pushing teams to produce more output with fewer resources.
* **The Software Factory and the "Slop Cannon"**: Modern development relies on a **software factory** model where deterministic triggers (such as automated bug classifiers or database performance monitors) initiate work autonomously. However, continuous acceleration without quality controls creates a **"slop cannon"**, flooding codebases with low-quality PRs and driving **software entropy**, which degrades the operating environment for future AI agents.
* **Three-Layer Quality Brakes**: To maintain velocity without compromising quality, teams must implement three sequential quality brakes:
  1. **Automated Checks**: Deterministic linting, type-checking, and unit tests run on cheap CPU cycles without consuming model tokens. Because automated checks **can lie** (e.g., green CI pipelines passing bad code), developers must guard against **tautological tests** that merely reassert implementations, **structure-sensitive UI tests** that inspect raw source code strings, and **unfailable tests** resulting from over-mocked APIs.
  2. **Deep Module Design**: Adopting John Ousterhout’s philosophy of **deep modules**—hiding complex implementations behind simple, clean interfaces—increases **locality** and **leverage**, preventing AI agents from writing fragile, structure-sensitive tests.
  3. **Automated Review (Dedicated AI Reviewers)**: Implementation agents become overloaded when forced to handle exploration, code modification, debugging, and style enforcement simultaneously in a single context window. Instead, teams should adopt a **two-part Red-Green-Refactor process**, using a separate, underloaded **Code Review Agent** powered by custom in-house standards (`coding-standards.md`). Automated review agents should **commit direct fixes** rather than leaving verbose comments for human reviewers.
* **Optimizing Human Review & Retrospectives**: Human attention should focus on critical changes. PRs must be categorized using the AWS framework into **two-way doors** (low-risk, easily revertible) versus **one-way doors** (high blast radius involving expensive data migrations or customer impacts). Reviewers should utilize visual sequence diagrams, pseudocode summaries, and automated **retrospective skills (`retro`)** that analyze PR history to continuously upgrade lint rules, update coding standards, and eliminate prompt bloat.

---

### 2. **"How I Shipped 2000 PRs Last Month — Trusting AI Agents" — Lauren Tan (Grok Bot / SpaceX AI)**

* **Ascending the Trust Graph**: Shipping thousands of PRs per month requires moving past the initial 1–5 agent phase—where developers constantly babysit and course-correct chats—to running **100+ parallel agents** by building systemic trust. Spawning massive agent workloads without high-trust environments leads to regressions and broken codebases.
* **The Michelin Kitchen Metaphor**: Software creation is better understood as a **Michelin Kitchen** than an assembly-line factory. Technologists act as head chefs setting up line cooks, equipment, recipes, and processes; even when agents write the code, humans remain fully responsible for the final product and craft.
* **Verification Skills & Control Glass**: Code correctness requires **empirical verification**. Tools like **Control Glass** instruct agents to autonomously run applications, analyze performance flame graphs, capture heap snapshots, and debug via the Chrome DevTools Protocol. Effective verification pairs a **reproducible CLI tool** (preventing agents from writing ad-hoc scripts each session) with a **Feature Map** (a materialized site map detailing UI routes and interactive DOM elements).
* **Codebases as Materialized Agent Memory**: LLMs naturally extend existing codebase patterns found in their context window. Unchecked anti-patterns and workarounds spread like viruses. Consequently, teams must adopt an **agent-friendly client framework (such as Dune)** that enforces strict structural boundaries, eliminates tech debt, and **bans code comments**, forcing agents to solve root causes rather than leaving explanatory band-aids.
* **Connecting Inner and Outer Loops**: High velocity is unlocked by connecting the **Inner Loop** (developer IDEs, cloud coding agents, and Cursor projects) with the **Outer Loop** (automated event triggers from Slack, Linear, Sentry alerts, and database logs via Grok Bot routines).
* **The 5-Step Hierarchy of Agent Trust**:
  1. Make anti-patterns **categorically impossible** through codebase architecture and data structures.
  2. Enforce **static analysis, compiler diagnostics, and strict CI lint rules**.
  3. Provide guidance through **rules, BugBot, and workflow skills**.
  4. Deploy **verification skills** for empirical runtime testing.
  5. Use **human code review and style guides** as the final, leanest layer.

---

### 3. **"Poteto on Shipping 1,000's of PR's a Month at SpaceX" — Matt Pocock & Lauren Tan (Poteto)**

* **Domain Expertise & Intent Articulation**: Domain expertise is more critical in the AI era than ever before. Because frontier models handle raw syntax effortlessly, the primary bottleneck in engineering is the human's ability to **articulate precise intent and vision** using compressed, high-leverage vocabulary.
* **Balancing Determinism and LLM Judgment**: Agents should not waste context windows or processing time re-inventing mechanical tasks. High-performing skill systems (like **PAC / pstack**) extract deterministic operations (such as Playwright scripts, AST code-mods, and CLI wrappers) into code, leaving LLMs focused purely on **non-deterministic reasoning and judgment**.
* **Orchestration via Chief-of-Staff Agents**: To manage high volumes of incoming issues without duplicating effort, teams deploy **Coordinator Agents (Chiefs of Staff)**. These executive agents supervise project queues, analyze broader issue patterns across multiple reports, and delegate targeted tasks to sub-agents.
* **Buffering & Gardening vs. Instant Execution**: Immediately launching single sub-agents for every bug report risks missing systemic patterns. Storing footguns and bugs in **artifact queues or buffer documents** allows developers and coordinator agents to identify root causes and perform **codebase gardening**.
* **Dark Factories and Sampling Quality Supervision**: Operating a continuous **"dark factory"**—where agents write, test, and merge PRs overnight—requires shift from reviewing every pull request to **sampling inspection**. Autopilot pipelines rely on **verifier agents and automated fuzzing** to test applications before merging, allowing engineers to review commit histories post-merge and fix recurring issues by updating lint rules.
* **Formal Verification and Language Evolution**: Transforming high-risk "one-way doors" into safe "two-way doors" will increasingly rely on **formal verification** (such as Lean, TLA+, or proof-integrated languages like **Bend**) to mathematically prove code correctness before execution.
* **Mining Transcripts to Build Custom Knives**: Developers should treat past session transcripts as a rich dataset. Using extraction workflows (like the **`recall` skill**), engineers should analyze points of manual intervention, turning repeated prompt corrections into reusable skills and custom lint rules to build their own **sharpened set of engineering tools**.

---

### 4. **"Uncle Bob on Software Fundamentals in the Age of AI" — Matt Pocock & Uncle Bob Martin**

* **AI Speed and the "Dog Dew" Problem**: AI agents generate code rapidly but frequently leave behind **"dog dew" (messy, unrefined code)**. If left uncleaned, messy code causes agents to thrash, break existing functionality, enter infinite fix loops, or give up entirely.
* **Reviving Historical Quality Metrics**: AI processing speed makes historically impractical software quality techniques viable in daily development:
  1. **CRAP (Change Risk Anti-Patterns) Scoring**: Blends test coverage and cyclomatic complexity to identify dangerous functions. AI agents can analyze CRAP scores and refactor complex functions in minutes.
  2. **Mutation Testing**: Automatically mutates source code operators (`+` to `-`, `<` to `>`) and executes test suites to ensure zero **surviving mutants**. Agents can execute overnight mutation runs in 30 minutes, plugging test coverage gaps without human fatigue.
* **"Lost in the Middle" & Minimizing Steering**: Piling extensive 5-to-10-page rule files into agent prompts fails because LLMs treat long text as **"guidelines, like Pirates of the Caribbean"** due to attention degradation (**"lost in the middle"**) in expanding context windows. Initial prompt instructions must be trimmed to the **absolute minimum**, relying instead on **post-implementation deterministic checks**.
* **The Multi-Agent Gauntlet Workflow**: To keep context windows focused and maintain high code quality, development should pass through a specialized multi-agent assembly line:
  1. **Specifier**: Converts human requirements into Gherkin acceptance criteria and UI QA procedures.
  2. **Coder**: Writes unit tests and initial feature code.
  3. **Cleaner**: Runs CRAP analysis and refactors messy implementations.
  4. **Hardener**: Executes mutation testing to enforce 100% test effectiveness.
  5. **QA Agent**: Converts QA procedures into executable UI test scripts to confirm functionality.
* **Human Disciplines vs. AI Values**: Human development habits like strict **Test-Driven Development (TDD)** exist to manage limited human short-term memory. While agents should not be forced to follow line-by-line TDD habits, they must uphold **human engineering values** (high coverage, low complexity, and verified correctness).
* **Agile Iteration vs. Spec-Driven "Plan-Maxing"**: Heavy upfront **spec-driven development ("plan-maxing")** mirrors failed 1970s waterfall methodologies, as agents frequently misinterpret complex upfront specifications. Because AI has reduced the **cost of code change to near zero**, teams should favor **agile feedback loops**—doing small increments, inspecting results, and refining architecture iteratively.
* **Enduring Value of Fundamentals**: Software remains the most complex activity humans undertake. AI agents are simply a higher **abstraction layer** above compilers and assembly code. Fundamental software principles—such as modularity, low coupling, deep interfaces, and clean architecture—remain essential because they structure complexity so both human minds and AI models can comprehend the system.

---

💡 Would you like me to generate an **in-depth comparison report** contrasting Uncle Bob's traditional software engineering principles with Poteto and Matt Pocock's modern AI agent workflows?
## Extract: Keywords, Connections, Behaviors & Flows

### 1. Keywords & Concepts (with Short Definitions)

* **Software Factory**: A development operational model where deterministic triggers (such as automated bug classifiers, Sentry crash alerts, or database performance monitors) autonomously initiate coding tasks rather than relying on human triggers.
* **Slop Cannon / Slop PRs**: The failure state resulting from unconstrained AI development velocity without quality controls, where agents flood repositories with low-quality PRs, fragile workarounds, and regressions.
* **Software Entropy**: The gradual cluttering and architectural degradation of a codebase, which degrades the operating environment for both humans and future AI agents.
* **Deep Modules**: John Ousterhout’s software architecture principle where complex implementations are hidden behind small, clean interfaces, maximizing locality and leverage.
* **Locality**: A measure of how cohesive and well-located code is, minimizing ripple effects across other modules when changes occur.
* **Leverage**: The high functional value callers obtain when invoking a simple interface backed by a deep, well-structured module implementation.
* **Structure-Sensitive Tests**: Brittle tests that inspect or bind tightly to internal implementation details (e.g., reading source files directly to check UI element ordering), causing test failures during routine refactoring.
* **Tautological Tests**: Flawed tests that merely reassert internal implementation constants or code statements (e.g., asserting `X_POST_LIMIT == 280`), providing false confidence without verifying behavior.
* **Unfailable Tests**: Tests rendered incapable of failing due to over-stubbing or excessive API mocking, masking runtime production bugs.
* **Quality Brakes**: Three sequential filters (Automated Checks, Automated Review, Human Review) implemented to decelerate slop production and maintain code quality while scaling velocity.
* **One-Way Doors vs. Two-Way Doors**: An AWS risk-classification framework. **Two-way doors** are easily revertible, low-risk changes; **one-way doors** carry a large blast radius (such as data loss, expensive schema migrations, or public service impacts) requiring intense review.
* **Merge Danger / Blast Radius**: The potential impact or extent of operational failure a pull request can cause if it fails in production.
* **Retrospective (`retro`)**: A continuous feedback mechanism where past agent sessions and PR reviews are mined to extract recurring errors, automatically updating lint rules, coding standards, and steering files.
* **Michelin Kitchen**: An engineering metaphor contrasting assembly-line mass production with a high-craft kitchen. Engineers act as head chefs designing line cooks, equipment, recipes, and processes, remaining fully responsible for the final product.
* **Trust Ladder / Trust Graph**: The evolutionary progression from micromanaging 1–5 agents (babysitting individual chats) to orchestrating 100+ autonomous agents by establishing strict codebase rules and verification loops.
* **Verification Skills**: Tools and CLI capabilities that empower AI agents to run applications, collect empirical performance data, inspect DOM elements, and self-debug runtime behavior.
* **Control Glass**: A specific verification skill utilizing Chrome DevTools Protocol (CDP) to take performance traces, heap snapshots, and debug applications autonomously.
* **Feature Map**: A materialized sitemap within a codebase detailing application routes, features, keyboard shortcuts, and interactive DOM elements to guide agents.
* **Dune**: An agent-friendly client framework designed to enforce single paved paths, strict architectural boundaries, and the categorical elimination of bad coding patterns.
* **Materialized Agent Memory**: The concept that the codebase itself acts as the primary context/memory for LLMs, as models naturally imitate and extend existing code patterns (both clean and messy).
* **Garden / Gardening**: A metaphor for codebase maintenance. Unchecked anti-patterns act as weeds spreading like a virus, requiring a dedicated "gardener" role to eliminate tech debt and enforce lint rules.
* **Inner Loop vs. Outer Loop**: The **Inner Loop** consists of developer IDEs, local agents, and active coding projects; the **Outer Loop** connects external event streams (Slack, Linear, Sentry, DB logs) via automated routines to feed work into the Inner Loop.
* **Chief of Staff / Coordinator Agents**: High-level executive agents (such as Cursor Projects) that supervise task queues, analyze broader issue patterns, delegate sub-tasks, and manage work without implementing code directly.
* **Buffer / Artifact Queue**: A staging document or queue where footguns and bug reports are stored before execution to allow humans and coordinator agents to identify macro-level patterns.
* **Sampling Supervision**: A quality assurance methodology replacing 100% manual PR inspection with statistical sampling and post-merge review of commit histories.
* **Dark Factory**: A fully autonomous operational state where AI agents build, test, fuzz, and merge PRs overnight without human intervention.
* **Formal Verification & Proof Languages**: Mathematical verification frameworks (e.g., Lean, TLA+, or Bend) that mathematically prove system invariants and code correctness before execution.
* **Dog Dew**: Messy, unrefined, or bloated code left behind by fast-moving AI agents, which causes agents to thrash, break features, or fail completely if uncleaned.
* **CRAP (Change Risk Anti-Patterns) Score**: A software metric combining cyclomatic complexity (number of execution paths) and test coverage to quantify function risk.
* **Mutation Testing**: A testing technique that automatically flips operators in source code (`+` to `-`, `<` to `>`) to verify if the test suite detects changes (kills mutants).
* **Surviving Mutants**: Code mutations that pass the test suite without triggering a test failure, exposing gaps in test suite effectiveness.
* **Lost in the Middle**: The degradation of LLM attention across long context windows, where instructions placed in the middle of long prompts are ignored.
* **Plan-Maxing / Upfront Specification**: Over-specifying features upfront before implementation, which often fails in AI development due to misinterpretation and shifting assumptions.
* **Cost of Code Change**: The effort and financial cost required to modify software, which has dropped near zero with AI, favoring rapid agile feedback loops over heavy upfront planning.
* **Tactical vs. Strategic Programming**: John Ousterhout's distinction between line-level coding ("tactical") vs. architectural design, system decomposition, and modular boundaries ("strategic").

---

### 2. Connections Between Concepts

* **Codebase as Memory ↔ Slop Propagation**: Because LLMs treat the surrounding codebase as context memory, any workarounds or anti-patterns left behind ("dog dew") spread like a virus across future sessions. This accelerates software entropy and creates a "slop cannon".
* **Deep Modules ↔ Test Sensitivity**: Applying deep module design (hiding complex logic behind simple interfaces) directly prevents structure-sensitive and tautological tests. It narrows the surface area exposed to agents, ensuring tests inspect external behavior rather than internal implementation details.
* **Deterministic Tools ↔ Context Window Efficiency ("Lost in the Middle")**: Long prompt steering files cause agents to ignore instructions placed in the middle of prompts due to attention decay. Offloading constraints to deterministic CLI tools, compilers, and linters preserves context window budget and keeps agents in their optimal reasoning zone.
* **Verification Skills ↔ Trust Ladder ↔ Dark Factory**: Empirical runtime verification (Control Glass, CLIs, Feature Maps) allows developers to move up the Trust Ladder from 1–5 babysat agents to 100+ parallel agents. High trust enables autopilot execution ("dark factory"), where agents test, fuzz, and merge code independently.
* **Inner Loop ↔ Outer Loop ↔ Chief of Staff Orchestration**: Automated outer loop event triggers (Slack, Sentry, PlanetScale) feed into chief of staff / coordinator agents. These executive agents organize tasks into buffer queues, preventing duplicate work and driving inner loop agents.
* **Automated Review ↔ Red-Green-Refactor ↔ Overloaded Context Windows**: Implementation agents become overloaded when forced to balance exploration, feature coding, debugging, and style rules in a single context window. Splitting work into a two-part Red-Green-Refactor pipeline—where an underloaded Reviewer/Cleaner agent imposes custom coding standards in a separate context window—maximizes overall output quality.
* **One-Way Doors ↔ Formal Verification & Sampling Review**: High-risk "one-way door" PRs (data loss, expensive schema migrations) cannot rely on simple sampling review. They require strict human review or formal mathematical verification (Lean, TLA+, Bend) to convert one-way doors into safe two-way doors.
* **Low Cost of Code Change ↔ Agile Iteration vs. Waterfall Spec-Driven Development**: Because AI reduces the cost of code changes to near zero, heavy upfront specification ("plan-maxing") mirrors failed 1970s waterfall development. Agile feedback loops—writing small increments, running mutation/CRAP checks, and adjusting architecture—outperform static upfront specs.

---

### 3. Behaviors & Practices Recommended

* **Build Banned Patterns directly into Architecture**: Make bad patterns categorically impossible via strict data structures, restrictive client frameworks (like Dune), and architectural boundaries rather than relying solely on human style guides.
* **Ban Code Comments for Agent Workarounds**: Ban agents from leaving comments that explain away workarounds; force agents to solve root causes rather than placing explanatory band-aids on code.
* **Separate Coding Standards from Implementation Prompts**: Keep global steering files (`agents.md`) lean; place detailed coding rules in a dedicated `coding-standards.md` file consumed exclusively by an underloaded review agent.
* **Require Review Agents to Commit Direct Fixes**: Require automated code review agents to commit direct code fixes to the branch instead of generating verbose comments that increase human cognitive load.
* **Classify PR Risk using One-Way vs. Two-Way Doors**: Focus human review effort strictly on one-way door PRs (high blast radius, data loss, customer impact) while fast-tracking or sampling two-way doors.
* **Employ Pseudocode and Visual Diagrams for PR Summaries**: Summarize PRs using pseudocode and automated sequence/UML diagrams (e.g., using `show-me` skill / Mermaid) to accelerate human comprehension.
* **Establish a Dedicated "Gardener" Role**: Assign a developer or automated routine to audit codebases for creeping tech debt, write lint rules against emerging footguns, and perform codebase gardening.
* **Buffer Issues Before Execution**: Append bug reports and footguns to buffer documents or artifact queues first, allowing coordinator agents and humans to spot macro patterns before spawning sub-agents.
* **Extract Deterministic Operations into CLIs and CodeMods**: Extract mechanical tasks (AST refactoring, Playwright runs, CLI execution) into deterministic scripts, saving LLMs for non-deterministic judgment.
* **Mine Session Transcripts (`retro` / `recall`)**: Regularly analyze past chat session transcripts to identify where humans had to intervene, converting repeated prompt corrections into custom lint rules and reusable skills.
* **Revive Legacy Quality Metrics (CRAP & Mutation Testing)**: Run automated CRAP scoring to reduce cyclomatic complexity and execute mutation testing overnight to eliminate surviving mutants.
* **Maintain Modular Abstraction and Deep Interfaces**: Organize systems into deep modules with small interfaces and strict dependency rules to prevent agent confusion and lost-in-the-middle issues.

---

### 4. Flows & Processes Described

#### A. Three-Layer Quality Brake Flow
1. **Layer 1: Automated Checks**: Deterministic linting, compiler diagnostics, type-checking, unit tests, CRAP scoring, and mutation runs execute on cheap CPU cycles.
2. **Layer 2: Automated Review**: An independent review/cleaner sub-agent checks diffs against `coding-standards.md` in its own context window and commits direct refactoring fixes.
3. **Layer 3: Human Review / Sampling**: Humans focus attention on high-risk one-way doors using pseudocode summaries and blast-radius indicators, or sample commit logs post-merge.

#### B. Multi-Agent Gauntlet Assembly Line Workflow
1. **Specifier Agent**: Converts human requirements into Gherkin acceptance criteria and UI QA procedures.
2. **Coder Agent**: Implements feature logic, unit tests, and Gherkin scenarios.
3. **Cleaner Agent**: Evaluates code via CRAP analysis and refactors complex implementations.
4. **Hardener Agent**: Executes mutation testing to kill surviving mutants and enforce 100% test coverage effectiveness.
5. **QA Agent**: Converts the written QA procedure into an executable test script to empirically verify system behavior.

#### C. Outer-Loop to Inner-Loop Automation Flow
1. External events (Slack bug reports, Sentry crash logs, PlanetScale query alerts) trigger Outer-Loop connectors (Grok Bot routines).
2. Outer-Loop connectors pass context to Chief of Staff / Coordinator Agents (Cursor Projects).
3. The Coordinator Agent triages reports, checks buffer queues for macro patterns, and delegates tasks to sub-agents.
4. Sub-agents execute work within the Inner Loop using verification skills (Control Glass, CLI tools, Feature Maps).
5. Sub-agents run autonomous fuzzing/verification, merge PRs to main, and log commit records for post-merge human sampling.

#### D. Retrospective (`retro`) & Skill Extraction Flow
1. Session history and PR review comments are gathered after single agent sessions or across weekly PR batches.
2. The `retro` / `recall` skill analyzes human interventions, tool economy, navigation efficiency, and prompt bloat.
3. The workflow outputs new lint rules, updates `coding-standards.md`, refines navigation pointers in `agents.md`, and compiles custom skills.

---

🛠️ Would you like me to build a **tailored Markdown report artifact** or an **interactive quiz** testing key concepts from these AI engineering workflows?