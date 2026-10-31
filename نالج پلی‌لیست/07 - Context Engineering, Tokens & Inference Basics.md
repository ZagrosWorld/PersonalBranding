# 07 - Context Engineering, Tokens & Inference Basics

## Summary

### 1. LLM Fundamentals: Tokens, Vocabularies & Tokenization

* **Tokens as the Currency of LLMs**: LLMs do not process raw text directly; text is translated into **tokens**—representing words, subwords, individual characters, or punctuation—which are mapped to numerical **token IDs**.
* **Token Billing & Cost Calculation**: Models charge separately for **input tokens** (prompts) and **output tokens** (generated text), typically calculated per 1,000 tokens. Total cost equals \\(\left(\frac{\text{Input Tokens}}{1000} \times \text{Input Rate}\right) + \left(\frac{\text{Output Tokens}}{1000} \times \text{Output Rate}\right)\\).
* **Model Vocabularies & Tokenizer Differences**: Every LLM architecture utilizes a distinct **token vocabulary**. The exact same text prompt processed by different tokenizers (e.g., OpenAI's `ticktoken` using `o200k_base` vs. Gemini or Claude tokenizers) yields different token counts and costs.
* **Byte Pair Encoding (BPE) & Vocabulary Size**: Tokenizers build vocabularies by grouping frequently co-occurring characters into subword chunks. Expanding vocabulary size (e.g., from 1,000 to 200,000 tokens) allows models to encode text into **fewer, larger subword tokens**, increasing processing efficiency. However, larger vocabularies increase model memory overhead and parameters.
* **Impact of Rare Words & Code Languages**: Unusual words (e.g., "frabjous") or less common programming/spoken languages get split into numerous small subword tokens, consuming significantly more tokens than common languages or syntax.
* **Rule of Thumb**: In English text, **100 words equate to approximately 150 tokens** (an average of **1.5 tokens per word**).

---

### 2. Context Windows & Attention Dynamics

* **Working Memory Analogy**: The **context window** serves as the model's **working memory**, defining the total combined input and output sequence length the model can process at one time without forgetting earlier details.
* **Hard-Coded Limits**: Models possess fixed context limits—ranging from 4,000 tokens in older/smaller models to over 2 million tokens in frontier models. Exceeding this limit causes runtime API errors or abrupt generation cut-offs.
* **Anatomy of a Context Window**: Beyond user queries, context windows are filled by **system prompts**, **tool definitions**, **RAG document retrievals**, **message logs**, **Model Context Protocol (MCP) server schemas**, and **tool execution outputs**.
* **Quadratic Attention Scaling**: Self-attention mechanisms calculate pairwise relationships between all tokens in a sequence. Consequently, computational requirements scale **quadratically (\\(O(N^2)\\))**—doubling the sequence length requires **four times as much processing power**.
* **"Lost in the Middle" & Context Rot**: Larger context windows degrade model reliability. Models exhibit **primacy bias** (high attention to the start of the context) and **recency bias** (high attention to the end), while deprioritizing or missing details buried in the **middle of long context threads**.
* **Context Window Hygiene**: Coding agents and chat interfaces maintain performance when users **regularly clear message history** or apply **compaction** (generating summaries of past interactions) to keep the context lean.

---

### 3. LLM Inference & Serving Architecture

* **Inference vs. Training**: **Training** updates static model weights over months at high capital expenditure (**CAPEX**); **inference** runs those frozen weights against new user requests at runtime (**OPEX**), accumulating higher long-term operational costs.
* **Inference Engines & Routers**: Serving frameworks (e.g., **vLLM**, **Ollama**, **llama.cpp**) use OpenAI-compatible API endpoints to manage hardware resources and route requests dynamically based on prompt length and hardware availability.
* **Continuous Batching**: To maximize GPU hardware utilization, inference engines continuously group incoming requests into batches, instantly slotting in new requests as active ones finish.
* **Two Execution Phases**:
  1. **Prefill Phase (Compute-Bound)**: Reads the full input prompt in parallel, builds self-attention states, and populates the **Key-Value (KV) Cache**. Throughput is limited by raw GPU computational capacity (FLOPs).
  2. **Decode Phase (Memory-Bandwidth Bound)**: Generates output tokens **autoregressively one by one**, querying the stored KV Cache at each step. Throughput is limited by GPU memory bandwidth speed.
* **Latency Benchmarks**: Inference speed is evaluated by **Time to First Token (TTFT)** (measuring prefill latency) and **Inter-Token Latency (ITL)** (measuring generation speed per token during decode).

---

### 4. Prompt Caching & Latency Optimization

* **Prompt Caching vs. Output Caching**: **Output caching** returns identical pre-generated responses for duplicate queries; **prompt caching** stores precomputed **KV pairs** of static input prefixes so the model bypasses the heavy prefill phase on repeated context.
* **Prefix Matching Protocol**: Caching mechanisms match incoming prompts token-by-token starting from the very beginning. To leverage automatic caching, static content (**system prompts**, **reference documents**, **few-shot examples**, **tool definitions**) must be placed at the **front of the prompt**, while dynamic user queries must be placed at the **end**. Placing dynamic variables first invalidates the cache immediately.
* **Thresholds & Lifetime**: Prompt caching typically requires a minimum threshold of **1,024 tokens** before latency and cost savings outweigh cache lookup overhead. Caches are maintained dynamically in memory (ranging from 5–10 minutes up to 24 hours).

---

### 5. Test-Time Compute & Reasoning Models

* **Shift to Inference-Time Scaling**: Model intelligence is no longer constrained solely to pre-training compute (Train-Time CAPEX); **Test-Time Compute (OPEX)** allows models to dedicate additional computation at inference time to "pause and think" before generating answers.
* **Thinking Tokens & Reinforcement Learning**: **Reasoning models** are trained via reinforcement learning (RL) to generate hidden **intermediate reasoning tokens** (chain-of-thought scratchpads) to evaluate approaches, detect errors, and self-correct prior to writing the final output.
* **Three Test-Time Mechanisms**:
  1. **Chain-of-Thought (CoT)**: Step-by-step internal deliberation baked into the model architecture.
  2. **Tree Search & Verifiers**: Branching into multiple reasoning paths and leveraging a **verifier model** to score and select the best path.
  3. **Self-Consistency (Majority Voting)**: Sampling multiple independent reasoning paths at high temperature and selecting the majority answer.
* **Efficiency Scaling Law**: A smaller **3-billion parameter model** utilizing test-time search can outperform a **70-billion parameter model** on complex math and logic tasks.
* **Trade-offs**: Dedicating test-time compute increases response **latency**, increases **token costs**, risks **overthinking** (second-guessing correct answers on simple prompts), and necessitates **adaptive routing** to send simple queries to fast models and complex queries to reasoning pipelines.

---

### 6. Context Engineering: Architecture & Failure Modes

* **Context Engineering Defined**: The system-level discipline of programmatically assembling, structuring, and maintaining the entire information environment (**prompts**, **retrieved RAG documents**, **short/long-term memory**, **state**, **tool interfaces**) provided to an LLM during inference.
* **Context Engineering vs. Prompt Engineering**: **Prompt engineering** crafts the static instructions, role assignments, few-shot examples, and constraints. **Context engineering** encompasses prompt engineering within a broader runtime architecture, populating dynamic prompts (often 80% dynamic variables, 20% static prompt) with real-time state and memory.
* **Core Characteristics of Good Context**:
  1. **Relevance**: Including only details directly necessary for the task.
  2. **Structure**: Organizing data clearly with labels and delimiters.
  3. **Timing**: Injecting information only when required by the workflow step.
  4. **Compression**: Summarizing and filtering raw data inputs.
* **4 Agentic Failure Modes & Solutions**:
  1. **Context Poisoning**: An agent writes an incorrect note or hallucinated conclusion into context and treats it as ground truth. **Fix: Validate** outputs against real execution environments or APIs before adding them to context.
  2. **Context Distraction**: Overwhelming message history acts as a dominant pattern, causing the agent to repeat past actions endlessly. **Fix: Compact** history by summarizing or offloading details into permanent files.
  3. **Context Confusion**: Excessive tool definitions (tool sprawl) degrade tool choice accuracy. **Fix: Curate** tool schemas dynamically to match the current step.
  4. **Context Clash**: Conflicting or outdated information coexists within the window. **Fix: Prune** superseded data or re-instantiate a clean context window.

---

### 7. Agentic Context Flows & Dynamic Authorization

* **Traditional vs. Agentic Context**:
  * **Traditional Context (e.g., OAuth)**: Single user, single app, single login session, and static scope permissions connecting to a resource.
  * **Agentic Context**: Autonomous, dynamic, non-deterministic execution paths spanning multiple sub-agents, orchestrators, LLMs, external APIs, and MCP servers.
* **Multi-Dimensional Context Spectrum**:
  * **Linguistic Prompt**: User task expressed in natural language.
  * **Situational / Environment State**: Current operational status across orchestrators and services.
  * **Resource Context**: Capabilities and schemas of connected tools.
  * **User Context**: User identity, role, location, and permission scope.
  * **Model Context**: Model tuning specs and execution parameters.
  * **Task & Memory History**: Step-by-step action history, short-term conversational context, and long-term vector database retrievals.
* **Dynamic Delegation & Access**: Managing agentic systems requires continuous state tracking and fine-grained dynamic access evaluation across every delegated step in the workflow.

## Keywords, Connections, Behaviors & Flows

### 1. Keywords & Definitions

* **Token**: The fundamental unit of language processed by a Large Language Model (LLM), which can represent an individual character, a subword fragment, a whole word, or punctuation mapped to a specific numerical ID.
* **Tokenizer & Token Vocabulary**: A tokenizer is the tool that translates raw text into numerical token IDs using a model’s fixed **token vocabulary**, which contains all known words, subwords, and characters.
* **Byte Pair Encoding (BPE)**: An algorithm used to build subword vocabularies by iteratively grouping frequently co-occurring characters or subwords together into larger subword chunks to improve tokenization efficiency [54–58].
* **Context Window**: The maximum total boundary of input tokens (prompts, RAG context, system instructions) and output tokens that an LLM can actively hold and process within its working memory during a single session [61–62, 111].
* **Context Rot**: The phenomenon where an LLM or agent’s operational reliability and reasoning quality degrade as the volume of tokens inside its context window increases.
* **Attention Budget & Self-Attention**: The self-attention mechanism computes pairwise relevance weights across all tokens in a sequence; because computational requirements scale quadratically (\\(O(N^2)\\)), the attention allocated per token remains finite across a large window [6, 118–119, 122–123].
* **Lost-in-the-Middle Problem**: An emergent behavioral flaw where LLMs prioritize tokens located at the start (**primacy bias**) and end (**recency bias**) of a context window while ignoring or deprioritizing details buried in the middle.
* **Context Poisoning**: An agentic failure mode where an agent generates or skims incorrect information, saves it to its context window, and subsequently treats that erroneous note as immutable ground truth.
* **Context Distraction**: An agentic failure mode where an overwhelming accumulation of past message history acts as a dominant pattern, causing the model to endlessly repeat past actions rather than progressing.
* **Context Confusion (Tool Sprawl)**: An agentic failure mode caused by overloading the context window with excessive tool schemas and definitions, making it harder for the model to choose the correct tool [9–10, 14].
* **Context Clash**: An agentic failure mode occurring when contradictory or outdated pieces of information coexist within the same context window.
* **LLM Inference & Inference Engine**: Inference is the process of executing a trained, static set of model weights against real-time user prompts to produce output tokens [85–86]; an **inference engine** (e.g., vLLM, Ollama, llama.cpp) manages memory allocation, request scheduling, and routing to hardware.
* **Prefill Phase**: The compute-bound initial stage of LLM inference where the model reads the entire input prompt in parallel and generates key-value state representations [92–93, 101].
* **Decode Phase**: The memory-bandwidth-bound second stage of LLM inference where output tokens are generated autoregressively one by one, querying the precomputed key-value state at each step [93–94].
* **Continuous Batching**: A GPU scheduling technique used by inference engines to group incoming user requests dynamically into batches, instantly slotting in new requests as active ones finish to maintain maximum hardware utilization [90–91].
* **Key-Value (KV) Cache**: Stored matrix states calculated during the prefill phase at every transformer layer for every token, enabling the model to avoid re-processing prior prompt tokens during autoregressive decoding [92, 100–101].
* **Time to First Token (TTFT)**: A latency benchmark measuring the time elapsed from sending a prompt until the user receives the first generated token, representing the duration of the prefill phase [94–95].
* **Inter-Token Latency (ITL)**: A latency benchmark measuring the time elapsed between subsequent generated tokens during the decode phase.
* **Prompt Caching**: Storing precomputed **KV Cache pairs** of static input prompt prefixes in memory, allowing subsequent requests with identical prefixes to bypass the prefill phase [99–101].
* **Output Caching**: Storing complete, previously generated final outputs for exact duplicate user queries to bypass the LLM entirely [97–99].
* **Prefix Matching Protocol**: The sequential, token-by-token comparison technique used by prompt caching systems to match incoming requests against cached static prompt prefixes starting from position zero [106–108].
* **Train-Time Compute vs. Test-Time Compute**: **Train-time compute** represents fixed capital expenditure (CAPEX) spent pre-training model weights [126–127]; **test-time compute** represents flexible operational expenditure (OPEX) spent during inference to let the model pause and deliberate before producing an answer [128–129, 137–138].
* **Thinking Tokens & Reasoning Models**: Intermediate tokens generated by reasoning models (trained via reinforcement learning) into an internal scratchpad to work through logic, evaluate paths, and self-correct prior to emitting user-visible answers [130–132].
* **Verifier Model & Tree Search**: A test-time search strategy where an LLM explores multiple reasoning paths (branches) and uses a verifier model to score and select the most promising path.
* **Self-Consistency (Majority Voting)**: A test-time technique of running multiple independent reasoning chains at high temperature and selecting the final answer via majority consensus.
* **Adaptive Routing**: Programmatically inspecting incoming queries to route simple requests to fast single-pass models and complex queries to test-time reasoning pipelines.
* **Prompt Engineering vs. Context Engineering**: **Prompt engineering** is the art of crafting specific instruction text (roles, few-shot examples, constraints) [16, 19–22]; **context engineering** is the broader system discipline of programmatically assembling memory, state, dynamic RAG retrievals, and tools around the prompt at runtime [16, 19, 23–27, 72–74].
* **Retrieval-Augmented Generation (RAG)**: A context engineering pattern that uses hybrid (semantic and keyword) search to pull relevant information chunks out of external knowledge sources and inject them into the prompt window.
* **State Management**: Tracking the current step, outputs, and parameters across a multi-step agentic execution path to prevent context loss between sub-tasks [23–24, 34–35].

---

### 2. Connections Between Topics & Videos

```
+-----------------------------------------------------------------------------------+
|                            THE INFRASTRUCTURE PIPELINE                             |
|  [Text Prompt] -> [Tokenizer (BPE)] -> [Prefill Phase] -> [KV Cache / Caching]     |
|                         |                     |                 |                 |
|                         v                     v                 v                 |
|                  (Token Count)         (TTFT / Compute)   (Decode / ITL)          |
+-----------------------------------------------------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                           CONTEXT & REASONING DYNAMICS                            |
|  [Context Window Limits] -> [Quadratic Attention] -> [Lost in the Middle / Rot]   |
|            |                                                    |                 |
|            v                                                    v                 |
|  [Agent Failure Modes] <--- (Poisoning, Distraction, etc.) <---+                  |
|            |                                                                      |
|            v                                                                      |
|  [Context Engineering Solutions] -> (Validate, Compact, Curate, Prune)            |
|            |                                                                      |
|            v                                                                      |
|  [Test-Time Compute Engine] ------> (Thinking Tokens, Tree Search, Adaptive Route)|
+-----------------------------------------------------------------------------------+
```

* **The Hardware & Pipeline Connection (Tokens \\(\rightarrow\\) Inference \\(\rightarrow\\) Prompt Caching)**: Tokenization directly determines the sequence length sent to physical GPUs. When requests arrive at the inference engine, execution splits into a compute-bound **prefill phase** (building the KV Cache) and a memory-bandwidth-bound **decode phase** (generating tokens) [92–94]. **Prompt caching** directly targets the prefill phase by storing KV pairs of static prompt segments, eliminating redundant matrix calculations and lowering **Time to First Token (TTFT)** [100–101, 103].
* **Memory Constraints vs. Architectural Realities (Context Windows \\(\rightarrow\\) Attention \\(\rightarrow\\) Failure Modes)**: Because transformer self-attention scales **quadratically (\\(O(N^2)\\))**, expanding context windows imposes massive computational burdens and spreads the model’s finite attention budget thin [6, 122–123]. This causes **context rot** and the **lost-in-the-middle problem**. In multi-step agentic flows, unmanaged context growth breaks system reliability through four specific failure modes: **context poisoning**, **context distraction**, **context confusion**, and **context clash** [7–10].
* **Prompt Engineering vs. Context Engineering in Agent Architecture**: Prompt engineering optimizes static instruction styling (role assignment, few-shot examples, chain-of-thought, constraints) [20–22]. However, production AI agents rely on context engineering to wrap those instructions with dynamic runtime variables—injecting short/long-term memory, state tracking, hybrid RAG retrievals, and tool schemas [23–26, 74–77]. In mature systems, prompts often consist of **80% dynamic runtime context** and **20% static prompt instructions**.
* **Compute Scaling Spectrum: Train-Time CAPEX vs. Test-Time OPEX**: Traditional AI models rely on **train-time compute (CAPEX)**, freezing knowledge into static weights that execute a single unalterable forward pass per request [126–128]. **Test-time compute (OPEX)** shifts compute to runtime, allowing reasoning models to allocate dynamic processing budgets ("thinking tokens", tree search, verifiers) to deliberate before answering [128–134]. This creates an inference scaling law where smaller models using test-time search can outperform models over 20 times larger running standard inference.
* **Traditional OAuth Authorization vs. Dynamic Agentic Context Flows**: Traditional access control models manage single-user, single-app, single-login interactions using static OAuth tokens and scopes [29–33]. Agentic context flows operate non-deterministically across multi-agent systems, orchestrators, LLMs, and Model Context Protocol (MCP) servers, requiring multi-dimensional context tracking (user identity, environment state, resource capabilities, task history) to enforce dynamic fine-grained access [34–44].

---

### 3. Behaviors (Agents, Systems & Humans)

#### A. Developer & User Behaviors (Recommended Practices)
* **Maintain Context Hygiene**: Regularly **clear conversation histories** or execute **compaction** in coding agents to clear bloated memory and restore model responsiveness [66–68].
* **Structure Prompts for Automatic Caching**: Place all static content (**system prompts, documents, few-shot examples, tool schemas**) at the beginning of the prompt and keep dynamic variables (**user queries**) at the very end to maximize **prefix matching** [106–108].
* **Exercise Caution with MCP Servers & Tools**: Limit the number of connected Model Context Protocol (MCP) servers and tool definitions to prevent context bloat and **tool sprawl**.
* **Apply Adaptive Query Routing**: Route simple user requests to fast single-pass inference models and reserve high-cost reasoning pipelines for complex logic, math, or coding tasks.

#### B. Model & Inference Engine Behaviors
* **Primacy and Recency Attention Bias**: Models naturally pay high attention to tokens located at the start and end of a context window while ignoring or deprioritizing details in the middle.
* **Continuous GPU Request Batching**: Inference schedulers continuously insert new incoming queries into GPU processing slots as active requests complete, ensuring hardware stays fully saturated [90–91].
* **Internal Deliberation via Thinking Tokens**: Reasoning models generate hidden intermediate tokens as a working scratchpad to explore solutions, detect errors, and reconsider approaches before producing output text [130–132].
* **Overthinking on Simple Tasks**: Forcing reasoning models to run complex deliberation steps on trivial queries can cause the system to second-guess correct answers and degrade performance.

#### C. Agentic Failure Behaviors & Mandatory System Fixes

| Failure Mode | Observed Agent Behavior | Root Cause | System Fix & Mechanism |
| :--- | :--- | :--- | :--- |
| **Context Poisoning** | Agent continuously deletes functional code or executes bad operations based on its own false notes [7–8]. | The agent misinterprets data, writes a false conclusion to context, and treats its own note as ground truth. | **Validate**: Run conclusions against real execution checks, sandboxes, or API calls before writing them to context. |
| **Context Distraction** | Agent gets stuck repeating old actions and looping over prior steps [8–9]. | Overwhelming action history acts as the dominant pattern for next-token continuation. | **Compact**: Summarize long histories or move detailed logs out of context into permanent files. |
| **Context Confusion** | Agent fails tasks or picks incorrect tools despite having full access [9–10]. | Tool sprawl; presenting too many tool definitions overloads the model's decision-making [9–10]. | **Curate**: Filter tool definitions, presenting only the specific tools required for the current step [13–14]. |
| **Context Clash** | Agent makes contradictory decisions or gets confused by inconsistent state [10–11]. | Superseded notes and outdated logs coexist alongside corrected state notes in the window [10–11]. | **Prune**: Actively delete outdated notes or re-instantiate a fresh context window with clean state [13–14]. |

---

### 4. Step-by-Step Flows & Processes

#### 1. End-to-End LLM Generation Request Flow
```
[User Text Prompt]
        │
        ▼
 1. Tokenization (Text encoded into Token IDs via Vocabulary)
        │
        ▼
 2. Authentication & Data Center Routing (API Key validation)
        │
        ▼
 3. Hardware Scheduling (Continuous Batching allocation)
        │
        ▼
 4. Inference Execution Phase A: Prefill (Parallel reading & KV Cache generation)
        │
        ▼
 5. Inference Execution Phase B: Decode (Autoregressive step-by-step generation)
        │
        ▼
 6. Decoding (Token IDs translated back to text output)
```

#### 2. The Prefill and Decode Inference Stage Pipeline
1. **Prefill Phase (Compute-Bound)**:
   * The inference engine ingests the complete input prompt in parallel.
   * High-volume parallel matrix multiplication executes across GPU compute cores.
   * The system constructs and populates the **Key-Value (KV) Cache** for every input token across all transformer layers [92, 100–101].
2. **Decode Phase (Memory-Bandwidth Bound)**:
   * The model ingests the initial KV Cache and executes a forward pass.
   * It calculates a probability distribution across the entire token vocabulary to rank candidate next tokens.
   * The engine selects a token, appends it to the sequence, and updates the KV Cache [93–94].
   * The sequence repeats autoregressively one token at a time until a stop token is emitted [93–94].

#### 3. Automatic Prompt Caching Execution Flow
```
Incoming Request Prompt
        │
        ▼
Token-by-Token Prefix Match starting at Token 0
        │
  ├───[Match Found in Cache] ──► Retrieve precomputed KV Cache from memory
  │                              Bypass Prefill computation for cached prefix
  │
  └───[First Mismatch Token] ──► Stop Cache Lookup
                                 Run standard Prefill only on remaining new tokens
                                 Pass full KV Cache to Decode Phase
```

#### 4. Test-Time Compute Reasoning & Search Workflows
* **Tree Search & Verifier Flow**:
  1. Ingest query and generate initial intermediate reasoning tokens [130, 132–133].
  2. Branch the reasoning path into multiple candidate exploration chains.
  3. Evaluate each branch using an independent **verifier model** to score promise.
  4. Select the highest-scoring branch and continue generation until reaching the final answer.
* **Self-Consistency (Majority Voting) Flow**:
  1. Ingest query and execute \\(N\\) parallel reasoning paths at a high sampling temperature [133–134].
  2. Collect all independent candidate final outputs.
  3. Perform a majority vote across the generated answers.
  4. Return the consensus answer to the user.

#### 5. Dynamic Context Engineering Agent Lifecycle
1. **Initialization**: Receive user task and assemble static base prompts, core instructions, and system tools [3–4, 26].
2. **Dynamic Context Processing**:
   * Execute hybrid RAG search to pull relevant documentation chunks [24–25].
   * Retrieve short-term state and long-term user preferences from vector databases.
   * Construct runtime prompt comprising **80% dynamic content** and **20% static prompt**.
3. **Execution & Context Hygiene**:
   * **Validate**: Verify tool execution outputs against real APIs or environments before adding notes to context.
   * **Curate**: Filter tool definitions dynamically, presenting only tools relevant to the active sub-task.
   * **Prune**: Remove superseded or conflicting statements to eliminate context clash.
   * **Compact**: Summarize message history or offload logs to external files when token counts approach window limits [12, 14, 67–68].
