# 23 - Agent Skills, Memory & Knowledge Access

## Summary

Here is a detailed, key-point summary of all five sources, organized by topic.

---

### 1. 5 Best Practices for Building AI Agent Skills
**Agent skills** represent **procedural knowledge** provided to an AI agent in a simple `skill.md` markdown file inside a folder. While the model already possesses general knowledge, skills teach it your specific way of performing a multi-step job.

* **Best Practice 1: The Description is the Trigger.** Skills open with a YAML frontmatter header containing a **name (max 64 characters)** and a **description (max 1,024 characters)**. At startup, the agent only loads names and descriptions into context to save context window space. The description must state **what the skill does** and **when to run it**, and should be slightly **"pushy"** because LLMs tend to under-trigger.
* **Best Practice 2: Build from Real Expertise.** Skills should be synthesized from real hands-on task execution or existing team artifacts (runbooks, pull request reviews, past reports). The highest-value additions to a skill body are **gotchas**—environment-specific facts and past corrections that defy standard assumptions.
* **Best Practice 3: Spend Context Wisely.** Keep the `skill.md` body **under ~500 lines or ~5,000 tokens**. Only include information the model does not already know. For larger skill content, use **progressive disclosure** by placing detailed documentation in a `references/` subfolder, which the agent opens only when needed.
* **Best Practice 4: Make Use of Deterministic Scripts.** For fragile, exact steps (such as mathematical reconciliation or precise operations), replace LLM instructions with hard-coded code placed in a `scripts/` directory. Running **deterministic scripts** saves context tokens and eliminates probabilistic errors across runs.
* **Best Practice 5: Vet a Skill Before You Run It.** Because skill folders can execute code with full access to local file systems and API keys, external skills pose security risks. Audits show **35% of public skills contain security flaws**, and **13% contain critical issues** like prompt injections or malware. Skills must be audited like any third-party software dependency.

---

### 2. Knowledge Architecture Frameworks: Skills vs. MCP vs. RAG vs. Memory
Relying solely on stuffing raw context (runbooks, dashboards, customer history) into an agent's context window can cause the model to get lost or fail to act appropriately for a specific environment. Instead, effective agent architectures combine four distinct knowledge mechanisms:

* **Agent Skills (Procedural Knowledge):** Repeatable, step-by-step **instructions and operational workflows** loaded via progressive disclosure when a task requires them.
* **MCP / Model Context Protocol (Tool & System Access):** A standard client-host-server protocol that connects the agent to **external systems and live data sources** (such as logging stacks, metrics, and databases) without requiring custom integration code.
* **RAG / Retrieval-Augmented Generation (Documented Knowledge):** Searches and retrieves relevant static information stored in **vector databases** via **semantic search** when the agent needs factual documentation.
* **Memory (Learned Experience):** Knowledge accumulated directly by the agent from **past operational experience and previous task runs**.

#### **Core Rule of Thumb:**
* **Written down by a human** \\(\rightarrow\\) **RAG**
* **Learned from agent experience** \\(\rightarrow\\) **Memory**
* **Repeatable procedure** \\(\rightarrow\\) **Agent Skill**
* **External system connection** \\(\rightarrow\\) **MCP**

---

### 3. The Four Types of Memory (The CoALA Framework)
Grounded in the academic **CoALA (Cognitive Architectures for Language Agents)** framework, AI agents require four distinct types of memory to move beyond simple chatbots:

1. **Working Memory (Context Window / RAM):** Represents everything the agent can see in the current prompt/session. It is fast and directly accessible, but **volatile** (cleared when the session ends) and subject to performance degradation if overfilled.
2. **Semantic Memory (Knowledge Base):** Stores persistent project facts, conventions, build commands, and rules. In production, this is frequently implemented as simple root files like `CLAUDE.md` or as vector knowledge graphs.
3. **Procedural Memory (Skill Execution):** Stores step-by-step instructions on **how to perform tasks** using **agent skills** (`skill.md`). It relies on **progressive disclosure** to keep working memory lean.
4. **Episodic Memory (Experience Log):** Contains distilled notes and outcomes from **past sessions and decisions**. Rather than storing raw transcripts, production systems distill experiences into actionable insights. A key engineering challenge is **managed forgetting** of obsolete data.

#### **Memory Requirements by Agent Complexity:**
* **Reflex Agents (e.g., thermostats):** Require only **Working Memory**.
* **Task-Specific Bots (e.g., password reset):** Require **Working + Procedural Memory**.
* **Autonomous Coding Agents:** Require all four types (**Working, Semantic, Procedural, and Episodic Memory**).

---

### 4. Loop Engineering & Agentic Automation
**Loop Engineering** is the practice of designing automated systems that handle prompting, checking, and iterating for an AI agent, replacing manual single-prompt engineering.

#### **The 4-Stage Agentic Loop:**
Every iteration consists of four stages: **Goal \\(\rightarrow\\) Action \\(\rightarrow\\) Observe \\(\rightarrow\\) Adjust**.
* **Verifiable Goals:** Goals must contain **explicit, verifiable stopping conditions** (e.g., *"stop when all unit tests pass"*) rather than vague objectives.

#### **System Components Built Around the Loop:**
* **Triggers:** Scheduled cron jobs or event-driven **hooks** (e.g., pull request openings) that initiate the loop.
* **Context Engineering & The Spine:** Techniques to compact context alongside a **spine** (persistent state stored in markdown files) that tracks progress across loop iterations.
* **Tools & Sub-Agents:** Access to external tools via **MCP or APIs**, and dedicated **sub-agent checkers** running on separate context/models to evaluate output independently.

#### **Pitfalls & The Human-in-the-Loop Requirement:**
Automated loops still require human oversight to prevent four major risks:
1. **Unverified Code:** Shipping code generated without human validation.
2. **Comprehension Debt:** The growing gap between total generated system code and human understanding of the codebase.
3. **Intent Debt:** Agents fixing code technically while violating broader business intentions (prevented by documenting intent in files like `AGENT.md`).
4. **Cognitive Surrender:** Blindly accepting AI outputs without critical review.

---

### 5. Real-Time Web Access & Web Data Infrastructure
Pre-trained LLMs have a static **knowledge cutoff date**. When asked about real-world events, prices, or laws that change post-training, they produce **hallucinations** due to missing knowledge. While humans spot AI errors, autonomous agents can execute bad decisions at scale, triggering multi-agent failure cascades (**Garbage In, Garbage Out / GIGO**).

#### **The Web Data Infrastructure Layer:**
Direct LLM web scraping often fails due to CAPTCHAs, bot blocks, and heavy, unformatted HTML. Reliable access requires a dedicated **Web Data Infrastructure Layer** feeding a live **Knowledge Layer**.

#### **The 5 Pillars of Trustworthy Web Data:**
1. **Grounded:** Every claim includes clickable, verifiable **citations** back to the source.
2. **Deep:** Delivers full web pages, documents, and structured metadata rather than brief one-paragraph snippets.
3. **Fresh:** Real-time data synchronization matched to the specific rate of decay (minutes for e-commerce pricing, hours for news, days for laws).
4. **Formatted:** Converts raw, token-heavy HTML into token-efficient **Markdown or structured JSON**.
5. **Timely:** Low latency (seconds to milliseconds) ensuring context arrives prior to inference.

## Keywords, Connections, Behaviors & Flows

Here is an exhaustive, source-grounded breakdown of all five videos, organized into the requested four sections.

---

### 1. Keywords & Short Definitions

* **Agent Skill:** **Procedural knowledge** provided to an AI agent in a simple `skill.md` markdown file inside a dedicated folder, teaching it specific operational ways to perform a multi-step job.
* **YAML Frontmatter:** The top metadata header in a `skill.md` file containing a **`name` (max 64 characters)** and a **`description` (max 1,024 characters)**.
* **Trigger:** The skill `description` embedded in YAML that determines whether an agent executes a skill at startup; descriptions must explicitly state **what the skill does and when to run it**.
* **Gotchas:** **Environment-specific facts and past human corrections** that defy standard LLM training assumptions, serving as the highest-value content in a skill body.
* **Progressive Disclosure:** A design pattern where an agent loads only lightweight indices (`name` and `description`) into context at startup, opening full instructions, subfolders (`references/`), or scripts only when a task explicitly calls for them.
* **Deterministic Scripts:** Code placed inside a `scripts/` directory executed by an agent for fragile, mathematical, or exact steps to **eliminate probabilistic guessing and save context tokens**.
* **Skill Vetting:** The security practice of auditing third-party agent skills before execution to prevent **prompt injection, malware, or unauthorized access to local file systems and API keys**.
* **Model Context Protocol (MCP):** An open client-host-server protocol that connects an agent (the MCP host) to external logging stacks, databases, metrics, and systems (MCP servers) without custom code.
* **Retrieval-Augmented Generation (RAG):** A document retrieval mechanism that performs **semantic search over vector databases** containing human-written static documents (manuals, dependency maps) to inject relevant text chunks into context on demand.
* **Memory:** **Experiential knowledge** accumulated directly by an agent from past operational runs and interactions, rather than static human documentation.
* **CoALA Framework:** Standing for **Cognitive Architectures for Language Agents**, an academic framework mapping four distinct memory types required by modern AI agents.
* **Working Memory:** The fast, directly accessible, but **volatile context window (RAM equivalent)** containing active prompts, system instructions, and immediate conversation history.
* **Semantic Memory:** **Persistent project facts, conventions, and architectural rules** stored in vector knowledge graphs or project files like `CLAUDE.md`.
* **Procedural Memory:** Knowledge of **how to perform tasks step-by-step** utilizing progressive disclosure of agent skills (`skill.md`).
* **Episodic Memory:** Distilled, compressed records of **past session outcomes, debugging lessons, and decisions** that enable continuous learning over time.
* **Reflex Agent:** A simple AI agent (such as a thermostat or basic routing bot) that operates relying exclusively on **Working Memory**.
* **Task-Specific Agent:** A narrow bot (such as a password reset agent) requiring **Working Memory and Procedural Memory**.
* **Autonomous Coding Agent:** A complex agent that requires **all four memory types** (Working, Semantic, Procedural, and Episodic Memory) alongside tool access.
* **Loop Engineering:** The engineering discipline of building automated systems that iterate an agent through continuous **prompt-check-adjust loops** until a goal is met.
* **Verifiable Goal:** An agent objective designed with **explicit, measurable stopping conditions** (e.g., *"stop when all unit tests pass"*) rather than vague commands.
* **Spine:** Persistent state stored in markdown files within an agentic loop to log **past actions, attempts, and outcomes** across loop iterations.
* **Triggers (Loops):** Event-driven **hooks** (such as pull request openings or file edits) or scheduled **cron jobs** that initiate an automated agentic loop.
* **Sub-Agent / Checker:** A secondary agent operating on a separate context window or model that **independently reviews and verifies** the main agent's work.
* **Comprehension Debt:** The growing gap between the **total amount of AI-generated code** in a codebase and the degree to which **human developers understand it**.
* **Intent Debt:** The divergence that occurs when an agent makes technical fixes that satisfy automated tests but **violate underlying business objectives** (mitigated by documentation like `AGENT.md`).
* **Cognitive Surrender:** The failure mode where humans **blindly accept and approve AI-generated outputs** without critical evaluation.
* **Garbage In, Garbage Out (GIGO):** System failures and multi-agent failure cascades caused by feeding **outdated, hallucinated, or unformatted web data** into LLMs.
* **Web Data Infrastructure Layer:** A specialized technical layer that scrapes, formats, and delivers **fresh real-time web data to an LLM's knowledge layer** while bypassing bot blocks and CAPTCHAs.
* **5 Pillars of Trustworthy Web Data:** Data properties requiring context to be **Grounded, Deep, Fresh, Formatted, and Timely** [80–86, 93].
* **Managed Forgetting:** The engineering challenge in episodic memory of **purging obsolete or invalid historical details** so performance does not degrade.

---

### 2. Connections Between Topics & Between Videos

* **Procedural Memory is Implemented via Agent Skills:** Both *5 Best Practices for Building AI Agent Skills* and *The Four Types of Memory* identify `skill.md` files as the core mechanism for **procedural memory**. Both highlight that skills rely on **progressive disclosure** to prevent context window overflow.
* **Agent Skills and MCP Function Inside Loop Engineering:** In *What Is Loop Engineering?*, skills are introduced during the **Context Engineering** stage to feed procedural instructions, while **MCP and APIs** are utilized during the **Action** stage to allow the agent to execute code, run commands, and access systems.
* **Distinguishing Knowledge Sources (RAG vs. Memory vs. Web Infrastructure):**
  * **RAG** pulls human-written static documents stored in vector databases.
  * **Semantic Memory** stores persistent project rules locally in simple files like `CLAUDE.md`.
  * **Episodic Memory** stores lessons learned directly by the agent from past experience.
  * **Web Data Infrastructure** feeds dynamic, real-time external data (prices, news, laws) from the live internet into the knowledge layer to overcome model training cutoffs.
* **Connecting Memory, the Spine, and Episodic Learning:** *Skills vs MCP vs RAG vs Memory* notes that agent memory records past errors and fixes. *The Four Types of Memory* categorizes this as **episodic memory** (distilled lessons like past debugging locations). *Loop Engineering* operationalizes this inside active loops using a **spine**—markdown files tracking what worked across loop iterations.
* **Mitigating AI Failures across Systems:**
  * **Probabilistic Errors:** Handled in skills by converting fragile/math steps into **deterministic scripts**.
  * **Business Logic Drift:** Handled in loop engineering by writing project objectives in **`AGENT.md` to prevent intent debt**.
  * **Hallucinations & Cascading Agent Failures:** Handled by the **5 Pillars of Web Data** to eliminate **GIGO** when agents interact without human oversight.
  * **Human Risk:** Prevented by pairing automated loops with **human reviewers** to stop **cognitive surrender and comprehension debt**.
  * **Security Vulnerabilities:** Handled by **skill vetting** to audit third-party code dependencies.

---

### 3. Behaviors (Agents, Systems, and Humans)

#### **Agent Behaviors**
* **Under-Triggering:** LLMs naturally tend to under-trigger skills, meaning they may skip using a relevant skill unless the YAML description is written to be slightly **"pushy"**.
* **Probabilistic Improvisation vs. Determinism:** When following text instructions, agents improvise their execution path. For exact requirements (such as mathematical totals), probabilistic execution causes **inconsistent outputs across multiple runs** unless delegated to hard-coded code.
* **Lack of Intuition at Scale:** Unlike humans who feel intuition or shame and slow down when an error occurs, AI agents **fail confidently, rapidly, and at scale**, passing flawed decisions to downstream agents and causing system cascades.
* **Progressive Loading:** At startup, agents inspect only lightweight indices (`name` and `description` \\(\le 100\\) tokens); they read full bodies or references only when a task explicitly matches.

#### **Human Behaviors & Responsibilities**
* **Supplying Real Domain Expertise:** Humans must write skills based on **authentic task execution, runbooks, and past review feedback**, capturing specific **gotchas** rather than asking the LLM to write generic instructions.
* **Defining Verifiable Goals and Intent:** Humans must define **explicit stopping conditions** for loops and document underlying business intentions in files like `AGENT.md`.
* **Preventing Cognitive Surrender:** Humans must actively inspect and verify AI-generated code rather than blindly accepting loop outputs.
* **Vetting Third-Party Skills:** Developers must inspect external skills like third-party software packages, checking file access and API key usage before execution.

#### **System Behaviors**
* **Web Data Infrastructure Formatting:** Systems must convert unstructured HTML (loaded with CSS/JS) into compact **Markdown or JSON**, handle anti-bot blocks, and deliver data milliseconds before inference.
* **Managed Forgetting in Memory:** Episodic memory systems must continuously compress raw transcripts into actionable insights and **actively purge obsolete project or user data**.

---

### 4. Step-by-Step Flows & Processes

#### **1. The 4-Stage Agentic Loop Process**
1. **Trigger:** The loop is initiated via an event-driven **hook** (e.g., pull request open, file change) or a scheduled **cron job**.
2. **Goal Evaluation:** The system evaluates the prompt against a **verifiable stopping condition**.
3. **Action:** The main agent performs work (edits files, executes code via **MCP/APIs**, or calls **deterministic scripts**).
4. **Observe:** The agent or an independent **checker sub-agent** observes the resulting output (unit test results, logs).
5. **Adjust:** The agent updates the persistent **spine** (markdown state file). If tests pass, it completes; if tests fail, it adjusts its approach and loops back to Stage 1.

#### **2. Progressive Disclosure Flow for Agent Skills**
1. **Startup / Indexing:** The agent loads only the lightweight index (YAML `name` \\(\le 64\\) chars, `description` \\(\le 1,024\\) chars) into working memory.
2. **Matching:** A user request arrives; the agent evaluates incoming prompts against skill descriptions.
3. **Skill Loading:** Upon a match, the agent loads the `skill.md` body (kept under \\(\sim 500\\) lines / \\(\sim 5,000\\) tokens) into the context window.
4. **On-Demand Resource Access:** If execution requires deeper context or exact logic, the agent opens detailed files in `references/` or executes code in `scripts/`.

#### **3. Web Data Infrastructure Flow (Raw Web to LLM Context)**
1. **Inference Demand:** An agent requests current web context (e.g., live e-commerce prices or news).
2. **Scraping & Bypass:** The infrastructure layer bypasses CAPTCHAs, bot blocks, and rate limits.
3. **Data Transformation:** Raw, token-heavy HTML (containing CSS/JS) is stripped and converted into token-efficient **Markdown or structured JSON**.
4. **Knowledge Layer Injection:** Fresh, cited (grounded), deep, and formatted data is delivered to the knowledge layer **milliseconds before inference** to prevent hallucinations.

#### **4. Decision Rule of Thumb for Knowledge Architecture**
* **Written down by a human in static docs?** \\(\rightarrow\\) Use **RAG**.
* **Learned directly from past agent operational experience?** \\(\rightarrow\\) Use **Memory (Episodic)**.
* **Repeatable, step-by-step procedure?** \\(\rightarrow\\) Use **Agent Skill (Procedural)**.
* **Live connection to external systems, logs, or databases?** \\(\rightarrow\\) Use **MCP**.
