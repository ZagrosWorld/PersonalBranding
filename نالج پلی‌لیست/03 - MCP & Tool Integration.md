# 03 - MCP & Tool Integration

## Summary

Here is a detailed, comprehensive summary synthesizing the key points across all 12 source videos in this notebook.

---

### **1. Core Concept & Fundamental Purpose of MCP**
* **Definition**: Introduced by Anthropic in late 2024, the **Model Context Protocol (MCP)** is an open-source standard designed to connect AI agents and Large Language Models (LLMs) to external tools, databases, software services, code repositories, and local file systems.
* **The "USB-C" Metaphor**: MCP functions like a **USB-C port for AI applications**. Just as a laptop uses a standardized USB-C interface to connect to monitors, external drives, or power supplies regardless of manufacturer, MCP provides a uniform protocol allowing any AI host to connect seamlessly to any peripheral data source or tool [92–94].
* **The Core Problem Solved**: LLMs are limited by their context window and static training data. Traditionally, developers had to write custom, ad-hoc integration code ("glue code") for every tool-model pair. MCP eliminates custom integrations by establishing a **model-agnostic, standardized abstraction layer**.
* **Model Agnostic & Ecosystem Growth**: MCP works across any LLM or framework (Claude, GPT, Gemini, or local models). A massive ecosystem of pre-built MCP servers already exists for popular tools such as GitHub, Slack, Jira, Postgres, Figma, Docker, and Google Drive.

---

### **2. MCP Architecture & Technical Primitives**

#### **Architectural Components**
* **MCP Host**: The main AI application or container where the LLM/agent runs (e.g., chat applications, IDE coding assistants, desktop applications).
* **MCP Client**: Resides inside the host app and maintains 1:1 client-server connections over the MCP protocol.
* **MCP Server**: A lightweight program sitting directly in front of a specific service or resource (e.g., Slack, database, local filesystem) that translates MCP requests into native actions.

#### **Transport Layer & Protocols**
* Communication relies on **JSON-RPC 2.0** messages.
* **Local Servers** (e.g., IDE plugins, local tools): Communicate over **Standard Input/Output (`stdio`)**.
* **Remote Servers**: Communicate over **HTTP with streaming support** (such as Server-Sent Events / SSE) and token authentication.

#### **The Three MCP Primitives**
MCP servers advertise capabilities through three core primitives [29, 61–62, 96–97, 127]:
1. **Tools**: Executable functions/actions that the LLM can invoke to perform side effects or operations (e.g., `search_database`, `create_jira_ticket`, `get_weather`).
2. **Resources**: Read-only contextual data, documents, or state items that the client retrieves on demand (e.g., database schemas, text files, API state).
3. **Prompts**: Pre-defined, reusable prompt templates designed to optimize model efficiency and standardize interaction patterns.

#### **Dynamic Runtime Discovery**
* Unlike rigid APIs, every MCP server exposes machine-readable catalog listings (`tools/list`, `resources/list`, `prompts/list`).
* Each tool definition includes its name, human-readable description, and **JSON input/output schemas**.
* **Runtime Adaptation**: The AI host queries connected servers at runtime ("What can you do?"), allowing agents to discover and utilize newly added tools automatically without redeploying code or retraining models [81, 98, 105–106, 128].

---

### **3. Security & Authentication Patterns**
Connecting AI agents to tools introduces significant security challenges around user identity and access privileges. Five distinct integration patterns exist, scaling from basic to enterprise-grade security [1–17]:

1. **Pattern 5: Direct Connection**: Agent connects directly using shared API keys or service IDs. Extremely simple, but offers **zero user visibility**—the tool cannot verify who the actual user is or enforce individual permissions [1–3].
2. **Pattern 4: Direct Connection + OAuth**: Integrates an identity provider so the user authenticates via OAuth (e.g., GitHub, Slack) [4–5]. While user identity is verified, the agent **impersonates the user**, and credentials can be long-lived (e.g., 90-day tokens stored locally) [6–8].
3. **Pattern 3: MCP Layer + OAuth**: Adds MCP as an abstraction layer between the agent and tools [8–9]. Eliminates the need for agents to understand tool-specific authentication formats [9–10].
4. **Pattern 2: Token Exchange & On-Behalf-Of Delegation**: Requires the **agent to authenticate itself** alongside the user [11–13]. The agent explicitly operates on behalf of the user, eliminating impersonation and establishing full end-to-end observability and auditing [11–14].
5. **Pattern 1: Vault + Short-Lived Credentials (Top Recommendation)**: Long-lived user access tokens are stored in a locked-down **Vault** [15–16]. When an action is requested, the Vault issues **short-lived temporary credentials** to the MCP layer, protecting against credential theft and replay attacks [15–16].

---

### **4. MCP vs. Alternative Technologies & Protocols**

#### **MCP vs. APIs (REST APIs)**
* **Not an API Replacement**: MCP does not replace traditional APIs; rather, **MCP servers sit in front of existing APIs as a standardized translation layer** [82, 90, 107–108].
* **Execution Layer Separation**: The LLM *never* directly executes API calls—it outputs text requesting an action, which an external **execution layer** processes [78, 81–83, 90].
* **Scalability Advantage**: Building custom integrations for 2 apps and 10 services requires maintaining **20 integration piles**. With MCP, this drops to **2 MCP clients + 10 reusable MCP servers (12 components)**, where adding a 3rd app simply reuses existing servers [79–80].
* **MCP vs. Raw OpenAPI Specs**: Passing full OpenAPI specs to an LLM educates the model on raw methods, but requires developers to maintain execution code, manage sandboxes, and perform manual multi-step operations (e.g., looking up channel IDs, formatting dates) [84–87]. MCP bundles complex workflows into high-level, clear actions.

#### **MCP vs. CLI (Command Line Interface)**
* **CLI Approach**: Agents run native shell commands (`cat`, `grep`, `curl`, `git`) using knowledge already baked into the LLM's training data.
* **Context Token Cost**: For local developer tools, loading full JSON schemas for dozens of MCP tools bloats the context window (e.g., the GitHub MCP server loads 80 schemas taking ~55,000 tokens upfront) [38, 43–44, 88]. CLI requires zero upfront token schema overhead.
* **Where MCP Wins**: MCP excels when there is an **abstraction gap** (e.g., rendering JavaScript-rendered Next.js pages via a headless browser MCP server vs. `curl` which returns un-rendered JS framework code, forcing complex reverse-engineering) [45–48]. MCP also simplifies OAuth token refreshes, per-user access control, and enterprise audit logging [50–51].
* **Hybrid Strategy**: Production systems should use **CLI for direct, composable file/git tasks** and **MCP when abstraction or governance is required**.

#### **MCP vs. RAG (Retrieval-Augmented Generation)**
* **RAG Purpose ("Knowing More")**: Fetches static, semi-structured, or unstructured text documents (PDFs, manuals, policy guides) to ground LLM responses with source citations. Follows a 5-step loop: *Ask → Retrieval → Return → Augmentation → Generation* [144–145].
* **MCP Purpose ("Doing More")**: A dynamic communication protocol enabling agents to query live application state, execute calculations, update databases, or drive automated workflows. Follows a 5-step loop: *Discover → Understand → Plan → Execute → Integrate* [147–149].
* **Synergy**: MCP and RAG are complementary—an agent can call RAG as one of its specialized tools through an MCP server.

#### **MCP vs. Skills**
* **MCP**: Connects agents to external real-time systems, providing permissioned data retrieval and tool execution [115–116, 120].
* **Skills**: Lightweight markdown folders containing prompt templates, instructions, and optional local scripts/examples [118–119]. Skills give models missing **domain knowledge** or enforce **strict output formatting** (making non-deterministic LLMs produce deterministic, standardized outputs) [117–118]. Skills are loaded into the context window only when relevant tasks arise.

#### **MCP vs. gRPC**
* **gRPC Capabilities**: High-performance, binary RPC framework built on HTTP/2 and Protocol Buffers (`protobuf`), ideal for low-latency, high-throughput microservices.
* **Semantic Context vs. Binary Efficiency**: MCP uses human/LLM-readable text (JSON-RPC) with rich natural-language semantic descriptions explaining *when and why* to call a tool [127–128, 134]. gRPC provides strict binary signatures (`protobuf`) without semantic context, requiring an extra **AI translation/adapter layer** [129, 131–134].
* **Future Architecture**: MCP serves as the **semantic "front door"** for AI dynamic discovery, while gRPC operates as the **high-speed engine** under the hood [136–137].

#### **MCP vs. ADK (Agent Development Kit)**
* **MCP (Anthropic)**: Solves **connectivity** (how an LLM speaks to external tools and data).
* **ADK (Google)**: Solves **orchestration and building** (an open-source Python framework providing structured building blocks like Agents, Tools, Memory, Events, and Runners to construct predictable single- or multi-agent architectures) [56, 64–69].
* **Complementary Execution**: ADK defines what the agent does and structures its reasoning loop, while MCP handles how those actions interact with external tools.

#### **A2A (Agent-to-Agent) vs. MCP**
* **MCP**: Governs **Agent-to-System/Tool** communication.
* **A2A**: Governs **Agent-to-Agent** communication, enabling multi-agent collaboration across different vendors or frameworks.
* **A2A Mechanics**: Agents publish standardized **Agent Cards** ("digital resumes") to advertise capabilities [20–21]. Communication is modality-agnostic (exchanging text, images, files) over HTTP using JSON-RPC 2.0, supporting long-running streaming updates via Server-Sent Events (SSE) [22–25].

---

### **5. Preparing Enterprise IT Architecture for AI Agents**
* **The High Failure Rate of Enterprise AI**: Over 90% of current enterprise AI projects fail because organizations attempt to "jam" LLMs directly into existing rigid, API star-topologies without architectural separation [154–155, 172–173].
* **The Biological Brain Blueprint**: Biological brains ignore ~99.8% of incoming sensory input, structuring processing into lower brain functions (primitive sensing), midbrain (routing/connectivity), and the forebrain/frontal lobe (executive decision-making and integration) [157–167].
* **Modern AI-Ready IT Architecture**:
  1. Replace direct star-network APIs with an **Orchestration Layer** (acting as the executive frontal lobe) [174–175, 180–181].
  2. Deploy **Specialized AI Agents** (acting like neural synapses) to handle targeted sub-tasks.
  3. Wrap enterprise applications (CRM, HRIS, Finance, Legal) and data lakes with **MCP Services**, cleanly exposing them as clear sets of *Tools* ("what can I do") and *Data Sources* ("what do I know") [176–179].

---

### **6. Hands-On MCP Server Quickstart Workflow**
Setting up a custom local MCP server requires minimal code using TypeScript:
1. Initialize an MCP server instance using `@modelcontextprotocol/sdk`.
2. Register a tool (e.g., `get_weather`) by providing a name, natural-language description, argument schema (validated via **Zod**), and an execution callback returning text contents.
3. Attach the server to a **Standard I/O transport (`stdio`)**.
4. Register the server with a local AI client (e.g., Claude Code CLI) via `claude mcp add` using `npx tsx main.ts`.
5. The host automatically discovers the tool at runtime and executes it upon user queries.

---

Would you like me to build a structured comparison table or outline a specific implementation diagram based on these concepts?

## Keywords, Connections, Behaviors & Flows

### **1. KEYWORDS and Key Terms**

* **Model Context Protocol (MCP)**: An open-source protocol introduced by Anthropic in late 2024 that standardizes how Large Language Models (LLMs) and AI agents connect to external tools, databases, APIs, code repositories, and file systems.
* **MCP Host**: The top-level AI application or workspace container (such as a chat app, desktop application, or IDE coding assistant) where the AI agent runs and manages one or more MCP clients.
* **MCP Client**: An internal component inside the MCP host application that opens client-server communication sessions to MCP servers over standard transport channels.
* **MCP Server**: A lightweight software program acting as a wrapper around a specific tool, database, code repository, or API service that translates standardized MCP client requests into native software operations.
* **USB-C Metaphor**: A conceptual analogy describing MCP as a universal interface (similar to a laptop's USB-C port) that allows any AI host to connect seamlessly to any peripheral tool or data server without custom wiring [92–94].
* **JSON-RPC 2.0**: The lightweight, text-based messaging protocol used by MCP and A2A to exchange structured JSON request and response payloads between applications.
* **Standard Input/Output (`stdio`)**: The transport protocol used when an MCP server runs locally on the same physical machine as the host application (e.g., an IDE plugin accessing a local file system) [30–31, 60].
* **Server-Sent Events (SSE) / HTTP Streaming**: The transport mechanism used by remote MCP servers and A2A agent connections over web infrastructure to support authentication tokens and streaming progress updates.
* **Tools (MCP Primitive)**: Discrete executable functions advertised by an MCP server that an LLM can invoke to perform side effects or operations, defined by natural language descriptions and input schemas.
* **Resources (MCP Primitive)**: Read-only data items, files, or documents (such as database schemas, application states, or text files) exposed by an MCP server for clients to read on demand.
* **Prompts (MCP Primitive)**: Pre-defined, reusable prompt templates advertised by an MCP server to optimize model context usage and standardize user interactions.
* **Dynamic Runtime Discovery**: The mechanism by which MCP servers expose machine-readable catalog endpoints (`tools/list`, `resources/list`, `prompts/list`), allowing agents to query and utilize available capabilities dynamically without code redeployments [81, 98, 105–106, 128, 132].
* **Execution Layer**: The application code surrounding the LLM that accepts the model's text-based decision, holds credentials, makes actual API requests, handles errors, and returns clean results back to the model.
* **Agent-to-Agent (A2A) Protocol**: An open communication standard governing peer-to-peer collaboration, task delegation, and workflow negotiation between multi-vendor AI agents over standard web infrastructure [19–20, 23].
* **Agent Card**: A standardized descriptor (acting like a digital resume) published by an A2A agent to advertise its skills, services, endpoints, and capabilities to peer agents [20–21].
* **Modality Agnostic Communication**: The capability of A2A agents to exchange diverse data formats—including text, images, files, and structured payloads—without being restricted to a single input type.
* **Agent Development Kit (ADK)**: An open-source Python framework developed by Google to structure, organize, and orchestrate internal agent execution loops, memory management, and multi-agent systems.
* **Runner (ADK)**: The core execution engine in ADK that receives user queries, dispatches them to agents, suspends agent execution at tool request yields, handles system updates, and resumes the agent loop [66–67].
* **Session State vs. Long-Term Memory (ADK)**: Short-term working memory within a single conversation session versus persistent historical knowledge and user preferences stored across multiple sessions.
* **Deterministic Workflow Agents vs. LLM-Driven Agents**: Categorization in ADK separating flexible, reasoning-based LLM agents from structured, deterministic workflow loops (sequential, parallel, loop-based).
* **Retrieval-Augmented Generation (RAG)**: An architectural pattern focused on expanding LLM knowledge ("knowing more") by searching static, semi-structured, or unstructured documents (PDFs, manuals) to supply grounded reference context in a 5-step loop.
* **Skills**: Lightweight markdown packages containing title metadata, prompt instructions, and optional local scripts that teach models domain-specific rules and enforce repeatable, deterministic output formats [117–119, 121].
* **Context Engineering**: The practice of curating complete context—including system roles, formatting rules, MCP tool outputs, and skills—into an LLM's context window to ensure precise outputs [112–113].
* **gRPC (Google Remote Procedure Call)**: A high-performance, open-source RPC framework running over HTTP/2 using binary Protocol Buffers (`protobuf`), built for high-throughput microservices [124, 128, 134–135].
* **Protocol Buffers (`protobuf`)**: The compact binary serialization format used by gRPC that provides strict method signatures without natural-language semantic context [128–129, 134–135].
* **AI Translation / Adapter Layer**: A custom middleware layer required when connecting AI agents to gRPC services to translate probabilistic natural-language intents into rigid binary RPC signatures [129, 131–134].
* **CLI (Command Line Interface)**: Terminal execution (`ls`, `cat`, `grep`, `git`, `curl`) used directly by AI agents to perform local tasks using pre-baked training knowledge without schema overhead.
* **Headless Browser MCP Server**: An MCP server wrapper (such as `Fetcher`) that uses a headless browser to render client-side JavaScript applications (e.g., Next.js) into plain text for LLM parsing [45–46].
* **Token Exchange / On-Behalf-Of Delegation**: A security pattern where agents authenticate alongside users to act via delegated permissions, establishing transparency, visibility, and token propagation [11–14].
* **Vault Pattern**: An enterprise security architecture where long-lived credentials are locked inside a secure vault, which issues short-lived temporary access tokens to the MCP layer [15–16].
* **Orchestration Layer**: An enterprise IT architectural layer (modeled after the human brain's frontal executive lobe) that spawns specialized AI agents to coordinate tasks across MCP-wrapped corporate applications [174–176, 180–181].

---

### **2. CONNECTIONS Between Topics and Concepts Across Videos**

* **MCP & REST APIs**: MCP does not replace REST APIs; **MCP servers sit in front of traditional REST APIs as standardized translation wrappers** [82, 107–108]. While building custom API integrations for \\(M\\) applications across \\(N\\) services results in \\(M \times N\\) piles of integration code (e.g., 20 integrations for 2 apps and 10 services), **MCP reduces this to \\(M + N\\) components** (2 MCP clients + 10 MCP servers = 12 total components), allowing future applications to reuse existing servers [79–80, 90].
* **MCP & CLI**: CLI handles direct, composable file and Git tasks with zero upfront token cost by utilizing commands already present in the LLM's training data. **MCP is selected when CLI encounters an abstraction gap** (e.g., rendering dynamic JavaScript web pages vs. `curl` dumps) or when enterprise-grade OAuth management, per-user permissioning, and audit logging are required [45–51].
* **MCP & RAG**: RAG focuses on **"knowing more"** by fetching static text documents (PDFs, handbooks) to ground model answers, whereas MCP focuses on **"doing more"** by executing live tool actions and querying real-time application states. **They work together as complementary patterns**, where an agent can invoke a RAG system as a specialized tool through an MCP server.
* **MCP & Skills**: MCP provides **secure real-time data access** to external live systems, while **Skills** provide **customized behavioral guidance** and output formatting via auto-loaded instruction packages [115–119, 120–121].
* **MCP & gRPC**: MCP serves as the **AI-native "front door"** for dynamic tool discovery using text-based JSON-RPC with natural language descriptions [127–128, 136]. gRPC operates as the **high-speed microservice engine** using binary protobufs over HTTP/2, requiring an **AI translation adapter layer** to bridge traditional microservices with probabilistic agents [129, 131–134, 136–137].
* **MCP & ADK**: MCP solves **external connectivity** (how agents speak to external data and tools), whereas Google's ADK solves **internal orchestration and framework architecture** (building agents, managing runners, and organizing session state) [56, 64–65, 74]. Developers plug any compatible MCP server directly into an ADK agent as a tool source.
* **MCP & A2A**: MCP governs **Agent-to-System/Tool** communication, while A2A governs **Agent-to-Agent** peer communication across different vendor ecosystems [19–20, 33]. In multi-agent enterprise setups, agents use MCP to query internal databases and A2A to coordinate with external supplier agents [32–33].
* **MCP & Enterprise IT Architecture**: Over 90% of enterprise AI projects fail when companies attempt to jam LLMs into existing star-network API topologies [154–155, 172–173]. Emulating the biological human brain, modern IT architecture utilizes an **Orchestration Layer** (frontal lobe) and **MCP Services** on internal applications (CRM, HR, Finance) so agents act as connecting **synapses** across systems [174–179].
* **MCP & Security Integration Patterns**: Tool integration scales across five security levels, moving from basic API keys with zero user visibility (Pattern 5) [1–3], to direct OAuth with user impersonation and long-lived tokens (Pattern 4) [4–8], to MCP abstraction layers (Pattern 3) [8–10], agent token exchange with delegated permissions (Pattern 2) [11–14], and locked-down **Credential Vaults** issuing short-lived access tokens to MCP (Pattern 1) [15–16].

---

### **3. BEHAVIORS Described**

* **Probabilistic LLM Agent Behavior**: Large Language Models never directly execute API requests or system calls; **they evaluate situations and output plain text or structured JSON messages expressing an intent to act**. Models autonomously select tools from catalog listings by evaluating natural language descriptions of when and why to use them.
* **Execution Layer Response**: Software surrounding the model intercepts the agent's text response, validates parameters, executes the actual native API calls or scripts, captures system responses, and formats them back into readable text for the model [78, 81–83, 86, 90].
* **MCP Server Action**: Accepts standardized JSON-RPC 2.0 requests from MCP clients, validates arguments against Zod schemas, translates parameters, authenticates, executes native operations against underlying databases/APIs, and returns text content [53, 81–82, 97].
* **MCP Host Application Action**: Queries connected MCP servers at startup (`tools/list`), injects available tool definitions into the LLM context window, and routes model tool call requests to the correct destination server [81, 98, 187–188].
* **A2A Agent Collaboration Behavior**: Siloed AI agents advertise their skills using **Agent Cards** [20–21]. When facing multi-step tasks, agents dynamically discover peer cards, negotiate work boundaries, swap multi-modal data over HTTP, and push real-time status updates via Server-Sent Events (SSE) [20–25, 33].
* **ADK Runner Loop Execution**: The runner receives user input, passes execution to the agent, **suspends agent execution at every yield point** to handle tool calls or state updates, commits changes to short-term session state or long-term memory, and returns control to the agent [66–67].
* **CLI Fallback & Reverse-Engineering Behavior**: When an agent uses raw CLI tools (`curl`) to fetch modern client-side rendered web pages (e.g., Next.js), it receives raw JavaScript bundles; the agent attempts to improvise by stripping tags, filtering JSON, and writing reverse-engineering Python scripts before failing or switching to a browser-rendered MCP server [46–48, 52].
* **Enterprise Architect & Developer Actions**: Developers replace repetitive custom API glue code by wrapping existing databases and microservices in reusable MCP servers. Enterprise architects decouple direct API connections by establishing central orchestration layers, short-lived credential vaults, and permissioned agent delegation [15–16, 174–176].

---

### **4. FLOWS and Processes as Step-by-Step Sequences**

#### **Flow A: Round-Trip MCP Tool Execution Process**
1. **User Prompting**: A user submits a query to the MCP host application (e.g., "My payment failed twice, please log a ticket").
2. **Capability Discovery**: The MCP host queries connected MCP servers using `tools/list` to retrieve available tool names, natural language descriptions, and JSON schemas.
3. **Context Injection**: The host passes the user query along with the catalog menu of discovered tools into the LLM context window.
4. **Model Intent Output**: The LLM evaluates the prompt and outputs a text message requesting tool execution (e.g., "Run Jira tool: create_ticket with title 'Payment failing'") without making network calls directly.
5. **Client-to-Server Routing**: The host application's MCP client intercepts the text request and forwards a structured JSON-RPC call to the Jira MCP server.
6. **Native Execution**: The Jira MCP server parses parameters, performs required channel/ID lookups, authenticates, and executes the underlying REST API call to Jira [81–82, 97, 189].
7. **Result Propagation**: Jira returns the generated ticket number to the MCP server, which formats the output as plain text and sends it back to the MCP client [81–82, 189].
8. **Final Generation**: The host application feeds the text result back into the LLM, which generates a final natural-language response for the user [81–82, 189].

#### **Flow B: 5-Step Retrieval-Augmented Generation (RAG) Process**
1. **Ask**: The user submits a question to the system (e.g., "What is our vacation policy?").
2. **Retrieval**: The system transforms the prompt into a search query and retrieves relevant static text passages from an external knowledge base (e.g., employee handbook PDF).
3. **Return**: The matching document passages are returned to the integration layer for context construction.
4. **Augmentation**: The system constructs an enhanced prompt combining the user's original query with the retrieved document passages.
5. **Generation**: The LLM processes the augmented prompt to generate a grounded answer with source citations.

#### **Flow C: 5-Step Model Context Protocol (MCP) Process**
1. **Discover**: The agent connects to an MCP server and queries available tools, resources, and endpoints.
2. **Understand**: The agent reads each tool's schema (inputs, outputs, and semantic descriptions) to learn how to invoke it.
3. **Plan**: The agent determines which tools to execute and outlines the invocation sequence required to complete the task.
4. **Execute**: The agent dispatches structured calls through the MCP runtime, executing tools and retrieving dynamic results.
5. **Integrate**: The agent incorporates returned results into its reasoning context to perform subsequent operations or deliver the final outcome [148–149].

#### **Flow D: Multi-Agent Retail Process (Combining MCP & A2A)**
1. **Database Query via MCP**: An internal Inventory Agent uses an MCP server to query database records regarding stock levels.
2. **Threshold Trigger**: The Inventory Agent detects that stock for a specific item has dropped below the reorder threshold.
3. **Internal Notification via A2A**: The Inventory Agent sends an A2A task request to an internal Order Agent.
4. **Agent Card Discovery**: The Order Agent inspects external supplier Agent Cards to evaluate available fulfillment services [20–21, 33].
5. **External Collaboration via A2A**: The Order Agent negotiates orders and streams real-time status updates with external Supplier Agents over HTTP/SSE using JSON-RPC 2.0 [22–25, 33].

#### **Flow E: Vault-Based Enterprise Security Authentication (Pattern 1)**
1. **User Authentication**: The user authenticates against an enterprise Identity Provider [4–5, 15].
2. **Vault Storage**: Long-lived user OAuth access tokens are securely locked inside an enterprise Credential Vault [15–16].
3. **Delegated Task Request**: The user delegates an operational task to an AI agent acting explicitly on their behalf [11–12, 15].
4. **Short-Lived Token Issuance**: Upon request, the Vault issues short-lived, temporary access credentials directly to the MCP layer [15–16].
5. **Permissioned Execution**: The MCP server executes tool actions using short-lived tokens, eliminating credential replay risks and logging full audit trails [14–16, 51].

#### **Flow F: TypeScript Local MCP Server Quickstart**
1. **Initialize Server**: Instantiate an `McpServer` object from the `@modelcontextprotocol/sdk` package in a `main.ts` file.
2. **Define Tool & Schema**: Call `server.tool()`, defining a tool name (e.g., `get_weather`), description, argument schema using **Zod** (e.g., `z.string()`), and an async execution callback.
3. **Attach Transport**: Instantiate a `StdioServerTransport` and connect the server instance to standard input/output.
4. **Register with Host**: Run `claude mcp add weather_example -- npx tsx /path/to/main.ts` to add the server globally to the AI host configuration.
5. **Runtime Call**: Launch the host assistant (e.g., Claude Code CLI); the host discovers `get_weather` dynamically and invokes the script when prompted by user queries.

---

💡 **Next Step**: Would you like me to generate a structured comparison table (e.g., comparing MCP, APIs, CLI, gRPC, and Skills side-by-side) or build a visual diagram of the enterprise Vault authentication architecture?
