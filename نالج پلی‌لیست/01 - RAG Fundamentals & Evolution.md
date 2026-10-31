# 01 - RAG Fundamentals & Evolution

## Summary

### **Foundations of External Knowledge & Knowledge Gap Solutions**

* **LLM Knowledge Boundaries & Knowledge Gaps**: Large language models (LLMs) are fundamentally frozen in time after their training cutoff date. They possess no internal awareness of post-training public events or private, proprietary enterprise data such as internal codebases, financial records, or client histories. Without external knowledge mechanisms, models rely solely on patterns baked into their weights, leading to confident hallucinations when queried on unlearned or missing facts.
* **Retrieval Augmented Generation (RAG) Architecture**: RAG addresses knowledge gaps by connecting an LLM to external, searchable data sources through a two-phase architecture. 
  * **Offline Indexing Phase**: Source documents (PDFs, Word files, text) are ingested, split into smaller chunks, and processed through an embedding model. The embedding model converts text chunks into high-dimensional numerical vectors that encapsulate their semantic meaning, which are then saved in a dedicated vector database.
  * **Online Query Phase**: When a user submits a query, a retriever uses the same embedding model to encode the prompt into a vector and performs a mathematical similarity search across the vector database. The database returns the top-K most semantically relevant text chunks (typically 3 to 5 passages), which are injected alongside the user query into the model's context window.
* **Core Advantages & Trade-offs of Basic RAG**: RAG provides modular flexibility, allowing developers to swap embedding models, vector stores, or LLMs independently without retraining. It ensures up-to-date responses, keeps proprietary data secure, dramatically reduces hallucinations, and naturally supports direct source citations. However, basic linear RAG introduces latency overhead for query embedding and database lookups, adds infrastructure complexity, and risks **retrieval failure** (silent failure) if the mathematical similarity search fails to retrieve the correct source document.

---

### **RAG vs. Long Context vs. Cache Augmented Generation (CAG)**

* **The Expansion of Long Context Windows**: Context window capacity has expanded exponentially from 2,000 tokens in GPT-3 (2020) to 128,000 tokens in GPT-4 Turbo (2023) and upwards of 1 million to 2 million tokens in models like Google Gemini 1.5 Pro. A 1-million-token window can hold roughly 700,000 words or 500+ pages of documentation.
* **Long Context ("No-Stack Stack") Mechanics**: Long context allows developers to bypass embedding models, chunking strategies, vector databases, and rerankers by directly pasting entire document sets into the LLM prompt. 
  * **Advantages**: Eliminates retrieval failure risks, removes database synchronization overhead, and excels at **"whole book" reasoning**—such as comparing product requirements against release notes to identify omitted items, which chunk-based RAG cannot easily retrieve.
  * **Disadvantages**: Compute costs scale linearly with token volume on every single API request. Processing long prompts creates substantial latency. Additionally, models suffer from the **"lost in the middle" effect**, where attention mechanisms attend strongly to the beginning and end of long prompts but experience accuracy drops when extracting facts buried deep in the middle. Furthermore, context windows cannot scale to infinite enterprise data lakes measured in terabytes or petabytes.
* **Cache Augmented Generation (CAG) Mechanics**: CAG preloads an entire bounded knowledge base directly into the LLM's context window once during an offline pre-computation phase. During processing, the transformer layers compute Key-Value (KV) matrices—representing the model's working memory of the ingested text—and persist this KV cache to memory or disk.
  * **Inference Efficiency**: Subsequent user queries append only the new question to the loaded KV cache. This avoids reprocessing source documents from scratch, delivering **10x to 40x inference speedups** and reducing API costs by up to 90% via commercial prompt caching services.
* **Strategic Selection Framework (RAG vs. CAG vs. Long Context)**:
  * **Long Context**: Best for single-use, bounded analysis of complex documents (e.g., analyzing a single legal contract or summarizing a standalone book) where setting up caching infrastructure is unnecessary.
  * **CAG**: Best for small, stable knowledge bases that fit within context limits (32k–100k tokens) and receive high query volumes (e.g., an internal HR policy chatbot or product manual). If knowledge updates frequently, the cost of re-computing KV caches negates its efficiency.
  * **RAG**: Essential for dynamic, frequently changing, or vast enterprise datasets scaling to millions of documents.
  * **Hybrid RAG + CAG**: Used in multi-step domains (such as hospital clinical decision support), where RAG retrieves relevant medical histories and papers, which are then loaded into a temporary CAG working memory for extended physician consultations.

---

### **Model Optimization: RAG vs. Fine-Tuning vs. Prompt Engineering vs. LoRA**

* **Prompt Engineering**: Optimizes model performance strictly at inference time by crafting structured system prompts, adding few-shot examples, specifying formatting requirements, or triggering step-by-step reasoning chains. It requires zero infrastructure changes and delivers immediate results, but cannot impart new or post-cutoff information.
* **Fine-Tuning Realities & Historical Shift**: Fine-tuning continues training a base model on a specialized dataset, adjusting internal model weights to bake in domain-specific patterns. 
  * While custom fine-tuned models historically outperformed generic models (e.g., 2023 legal fine-tunes beating stock GPT-4 97% of the time), modern frontier general-purpose models equipped with expanded context windows and test-time reasoning have since leapfrogged specialized fine-tuned models across industry benchmarks.
  * Fine-tuning incurs high costs for data curation, requires substantial GPU computing, risks **catastrophic forgetting** of general capabilities, and creates maintenance debt as newer base models emerge.
* **Modern Customization Decision Stack**: Rather than default to weight training, developers should follow a prioritized optimization hierarchy:
  1. Start with a capable **Base Model**.
  2. Apply **Prompt & Context Engineering** to structure instructions.
  3. Implement **RAG** if knowledge is fresh, dynamic, or proprietary.
  4. Package **Agent Skills** (modular `.md` procedural knowledge files detailing tool schemas and workflows) to teach operational tasks.
  5. Apply **Fine-Tuning / LoRA** only when specialized bottlenecks remain.
* **Niche Use Cases Where Fine-Tuning Persists**:
  * **Low-Latency Requirements**: Real-time voice agents require small, fine-tuned models to minimize response delay, as frontier reasoning models process too slowly.
  * **Model Distillation**: Training smaller student models using reasoning traces generated by large frontier teacher models.
  * **Low-Rank Adaptation (LoRA)**: Training lightweight, modular adapter layers on top of frozen base weights, drastically reducing compute overhead.
  * **Reinforcement Fine-Tuning (RFT)**: Utilizing automated, programmatic graders to score candidate model outputs and update parameters.

---

### **Vector Databases, Embeddings, & Multimodal RAG**

* **The Semantic Gap & Vector Databases**: Traditional relational databases rely on exact keyword or structured SQL matches, failing to capture the semantic nuance of unstructured content (images, audio, text). Vector databases bridge this **semantic gap** by representing data objects as multi-dimensional numerical arrays (embeddings) where conceptual proximity corresponds to mathematical distance.
* **Embedding Models & Vector Indexing**: Specialized embedding models extract abstract features across dimensions (e.g., CLIP for images, GloVe for text, Wav2Vec for audio). To evaluate millions of high-dimensional vectors efficiently without exhaustive brute-force comparisons, vector databases utilize **Approximate Nearest Neighbor (ANN)** indexing algorithms:
  * **Hierarchical Navigable Small World (HNSW)**: Constructs multi-layered graph structures connecting semantically close vectors.
  * **Inverted File Index (IVF)**: Partitioning vector space into discrete clusters to narrow search bounds.
* **Multimodal RAG Architectures**:
  * **Text-ify Everything RAG**: Converts non-text modalities into text prior to indexing (e.g., generating image captions via captioning models or converting audio to text via speech-to-text). It runs through standard RAG pipelines but loses subtle visual spatial relationships (such as color-coded diagram paths).
  * **Hybrid Multimodal RAG**: Performs vector searches across textual captions and transcripts, but stores pointers back to the raw media. Upon retrieval, it passes both the retrieved text and the original raw images/audio into a multimodal LLM.
  * **Full Multimodal RAG**: Uses a unified multimodal embedding stack where text, images, and audio are encoded into a shared vector space. Queries directly retrieve matching text passages, raw diagram frames, or audio clips based on cross-modal similarity.

---

### **Context Engineering & Advanced RAG Paradigms**

* **Context Engineering as the Core Bottleneck**: Advanced AI system performance is frequently limited not by model intelligence, but by **context engineering**—the real-time system capability to discover, assemble, govern, and present relevant data to the LLM.
* **Four Pillars of Context Engineering**:
  1. **Connected Access**: Utilizing zero-copy data federation to query distributed enterprise data where it resides without copying it to a central repository, preserving native permissions and freshness.
  2. **Knowledge Layer**: Applying entity resolution, semantic knowledge graphs, and decision traces to give raw data organizational meaning.
  3. **Precision Retrieval**: Filtering context by intent, user role, time, and policy to deliver lean, high-signal information.
  4. **Runtime Governance**: Enforcing live access security and compliance checks during retrieval and generation.
* **Advanced Retrieval & Filtering Techniques**:
  * **Hybrid Recall**: Combining keyword search (BM25 / TF-IDF) with vector semantic search to capture both exact terminology and broad intent.
  * **Reranking**: Using dedicated reranker models to evaluate top retrieved passages and sort them by task relevance.
  * **Context Compression**: Summarizing long documents and combining overlapping text chunks to maximize signal-to-noise ratios.
  * **GraphRAG**: Leveraging knowledge graphs to navigate structural entity relationships (e.g., identifying connected clients and associated contracts) alongside vector search.

---

### **Evolution to Agentic AI & Step-by-Step Multi-Agent Pipeline Implementation**

* **Evolutionary Trajectory of Information Retrieval**: Retrieval systems have evolved through five distinct eras: **Keyword Search** (TF-IDF/BM25 matching) \\(\rightarrow\\) **Semantic Search** (dense vector embeddings) \\(\rightarrow\\) **Linear RAG** (single-pass fetch-and-generate) \\(\rightarrow\\) **Advanced RAG** (reranking, hybrid search, context compression) \\(\rightarrow\\) **Agentic RAG** (autonomous, multi-step decision loops).
* **Agentic AI Fundamentals**: AI agents operate in autonomous perceive-reason-act-observe loops, leveraging tools, memory, and planning to execute goals with minimal human intervention. Agents use protocols like the **Model Context Protocol (MCP)** to standardize communication between LLMs and external enterprise services.
* **Practical Multi-Agent RAG Pipeline Implementation**: A complete agentic RAG backend architecture combining **CrewAI**, **watsonx.ai (Granite models)**, and **ChromaDB** operates across three sequential agent roles to eliminate cross-domain vector similarity noise:

```
User Query ──► [ Categorization Agent ] ──► Topic Classification (JSON)
                                                    │
                                                    ▼
               [ Retriever Agent ]      ──► Invokes query_collection_tool
                                                    │ (Searches isolated ChromaDB)
                                                    ▼
               [ Generation Agent ]     ──► Interpolates Context + Query
                                                    │
                                                    ▼
                                            Final Grounded JSON Response
```

  1. **Query Categorization Agent**: 
     * Configured with low max tokens (50) and low temperature.
     * Analyzes user input and maps it to a specific category (`technical`, `billing`, or `account`). 
     * Uses a Pydantic model (`CategoryResponse`) to enforce output JSON formatting.
  2. **Context Retriever Agent**: 
     * Receives the category output from the first agent and invokes a custom Python tool function (`query_collection_tool`). 
     * The tool routes the search exclusively to the matching isolated ChromaDB collection, executing vector embeddings and retrieving context tailored to that isolated domain.
  3. **Response Generation Agent**: 
     * Consolidates the original query, category, and retrieved ChromaDB context. 
     * Interpolates these elements into a structured prompt template and invokes the LLM to generate the final natural language response formatted as a validated JSON object.
* **Enterprise Deployment & Data Sovereignty**: Developers frequently deploy local open-source models using frameworks like `vLLM` or `llama.cpp` to maintain strict data sovereignty, keep sensitive data on-premises, and optimize custom KV cache runtimes for lower operational costs.

💡 Would you like me to create a visual comparison table or an interactive quiz testing key trade-offs between RAG, CAG, and Fine-Tuning based on your sources?

## Keywords, Connections, Behaviors & Flows

### **Keywords and Key Terms (with Definitions)**

* **LLM (Large Language Model)**: Neural networks trained on massive text corpora to predict the next token based on learned patterns. They are frozen in time after their training cutoff date and lack awareness of post-training events or private enterprise data.
* **RAG (Retrieval-Augmented Generation)**: A two-phase architecture (offline indexing and online retrieval) that queries external searchable vector databases to inject relevant document chunks into an LLM prompt, expanding external memory without costly retraining.
* **CAG (Cache-Augmented Generation)**: An alternative augmented generation approach that preloads an entire static knowledge base into the LLM's context window upfront during pre-computation, generating a key-value (KV) cache for fast and cheap subsequent queries.
* **Long Context**: Stuffing raw documents directly into massive context windows (e.g., 128k to 2M+ tokens) without retrieval pipelines or databases, allowing LLMs to use native attention mechanisms to analyze entire documents at once.
* **KV Cache (Key-Value Cache)**: The internal working memory calculated by transformer self-attention layers that represents how the model has encoded text it has read so far.
* **Prompt Caching**: Commercial API service where vendors save the KV cache of a common system prompt prefix, reducing repeat API costs by up to 90% and speeding up response times.
* **Fine-Tuning**: Continuing training on a base LLM using a specialized, focused dataset to adjust internal weights/parameters to learn domain-specific patterns or formatting.
* **LoRA (Low-Rank Adaptation)**: A parameter-efficient fine-tuning technique that trains small adapter layers sitting on top of locked base model weights, reducing compute and maintenance overhead.
* **RFT (Reinforcement Fine-Tuning)**: Training approach using prompt datasets and automated programmatic graders to score candidate outputs and update model weights toward correct answers.
* **Model Distillation**: Generating high-quality outputs/reasoning traces from a large teacher model and using them to fine-tune a smaller student model.
* **Prompt Engineering**: Crafting and structuring prompts (e.g., few-shot examples, step-by-step reasoning instructions, output formatting rules) to activate existing model capabilities without altering weights or retrieving data.
* **Vector Database**: A specialized database that stores unstructured data (text, images, audio) as high-dimensional mathematical vector arrays, enabling fast semantic similarity search.
* **Embedding Model**: Specialized neural network (e.g., CLIP, GloVe, Wav2Vec) trained to convert text, images, or audio into multi-dimensional numerical vectors capturing semantic meaning.
* **ANN (Approximate Nearest Neighbor)**: Fast indexing algorithms (like **HNSW** and **IVF**) used by vector databases to find near-closest vectors rapidly, trading slight precision for immense speed gains.
* **HNSW (Hierarchical Navigable Small World)**: Graph-based ANN indexing algorithm that builds multi-layered graphs connecting semantically similar vectors.
* **IVF (Inverted File Index)**: ANN indexing algorithm that partitions vector space into discrete clusters to narrow down search bounds.
* **Semantic Gap**: The disconnect between how traditional relational databases store data (exact text/tags) and how humans interpret meaning across unstructured media.
* **Context Engineering**: System engineering practice of discovering, assembling, ranking, filtering, and governing relevant data delivered to AI models at runtime.
* **GraphRAG**: Retrieval strategy that navigates structural entity and relationship graphs (e.g. connections between clients and contracts) alongside vector search to locate precise context.
* **Context Compression**: Summarizing long documents or merging overlapping text chunks to eliminate redundancy and maximize signal-to-noise ratio in prompt context.
* **Hybrid Recall**: Retrieval technique combining keyword search (BM25/TF-IDF) with vector semantic search to capture both exact literal matches and conceptual intent.
* **Reranking**: Using dedicated reranker models to reorder retrieved top-K vector passages by relevance before feeding them to the LLM.
* **Zero-Copy Data Federation**: Accessing enterprise data directly where it lives across databases, SAS platforms, or clouds without copying it to a central repository, preserving original permissions and data freshness.
* **Multimodal RAG**: RAG system capable of retrieving and reasoning over non-text data types (images, video, audio) alongside text.
* **Text-ify Everything RAG**: Multimodal RAG approach that converts images to text captions and audio to transcripts prior to indexing.
* **Hybrid Multimodal RAG**: Multimodal RAG system that searches over text/captions/transcripts but passes original raw media (images, audio) alongside text context to a multimodal LLM.
* **Full Multimodal RAG**: Multimodal RAG architecture using a shared multimodal embedding space where text, images, and audio are directly encoded and retrieved as vectors.
* **Agentic RAG / AI Agents**: Systems of LLM-powered agents operating in autonomous **Perceive-Reason-Act-Observe** loops, using tools, planning, and memory to execute multi-step retrieval and decision workflows.
* **MCP (Model Context Protocol)**: Standardized communication protocol regulating interactions between LLMs and external enterprise services, APIs, and tools.
* **Agent Skills**: Modular `.md` procedural knowledge files that detail schemas, instructions, and workflows for agents to perform specific operational tasks without fine-tuning model weights.
* **Docling**: Open-source document conversion tool used during offline ingestion to convert complex documents (PDFs, tables, graphs) into LLM-readable Markdown with metadata.

---

### **Connections and Trade-offs Across Concepts**

#### **1. RAG vs. CAG vs. Long Context**
* **Data Scale & Dynamism**: **RAG** scales to infinite enterprise datasets (terabytes/petabytes) and updates effortlessly by modifying vector indices. **CAG** is constrained to bounded knowledge bases (32k–100k tokens) that fit in context memory and require total cache re-computation when source data changes. **Long Context** bypasses vector databases entirely for single-use bounded files but incurs high token costs on every request.
* **Latency & Cost**: **RAG** adds latency and computing overhead per query due to embedding generation and vector lookups. **CAG** shifts compute to a single pre-computation pass, achieving **10x to 40x speedups** and up to **90% API cost reductions** via prompt caching for high-volume repeated queries. **Long Context** re-processes every document on every query, driving linear cost and latency scaling.
* **Accuracy & Failure Modes**: **RAG** risks **retrieval failure** (silent failure) if vector search misses critical chunks, but avoids noise by focusing LLM attention on lean "needles". **Long Context** and **CAG** eliminate retrieval failure by front-loading all documents, but suffer from the **"lost in the middle" effect** where LLMs attend poorly to facts in the middle of long prompts.
* **Synthesis / "Whole Book" Reasoning**: **RAG** struggles with cross-document gap queries (e.g., comparing product requirements against release notes to spot omitted features) because vector search only retrieves chunks mentioning keywords rather than missing gaps. **Long Context** excels at such global reasoning by providing full documents side-by-side.
* **Hybrid Implementations**: Complex systems (such as hospital clinical decision support) combine **RAG** (to query vast medical libraries and patient histories) with **CAG** (loading retrieved passages into temporary working memory for low-latency follow-up questions during patient consultations).

#### **2. RAG vs. Fine-Tuning vs. Prompt Engineering vs. LoRA**
* **Knowledge vs. Behavior**: **RAG** supplies dynamic external facts without touching weights. **Fine-tuning** modifies internal model weights to bake in domain-specific patterns and specialized behaviors. **Prompt Engineering** guides pre-existing weights without adding new data.
* **Historical Shift & Benchmark Evolution**: In 2023, custom fine-tuned models outperformed stock general models (e.g., legal fine-tunes beating GPT-4 97% of the time). By 2025, frontier general-purpose models with extended reasoning and massive context windows leapfrogged custom fine-tuned models across legal and financial benchmarks.
* **Prioritized Customization Hierarchy**: Developers should prioritize: 1) Base Model, 2) Prompt & Context Engineering, 3) RAG for fresh knowledge, 4) Agent Skills for procedural know-how, and 5) Fine-tuning / LoRA only as a last resort for specific bottlenecks.
* **Fine-Tuning Niche Survival**: Fine-tuning remains critical for **low-latency requirements** (e.g., real-time voice agents where reasoning models are too slow), **model distillation** (training smaller student models from teacher reasoning traces), **LoRA** adapter layers, and **Reinforcement Fine-Tuning (RFT)** with programmatic graders.

#### **3. Multimodal RAG Trade-off Hierarchy**
* **Text-ify Everything**: Easiest to implement, but loses spatial relationships, colors, and diagram paths.
* **Hybrid Multimodal RAG**: Retains text-based vector search, but passes raw images/audio alongside retrieved text to a multimodal LLM for rich reasoning; bounded by caption retrieval quality.
* **Full Multimodal RAG**: Uses a unified shared vector space with specialized encoders (CLIP, GloVe, Wav2Vec) for direct cross-modal retrieval; offers maximum grounding but demands high compute and complexity.

#### **4. Traditional RAG vs. Agentic RAG**
* Traditional linear RAG executes fixed single-pass retrieval regardless of query difficulty.
* Agentic RAG transforms retrieval into a dynamic tool invoked inside an autonomous perceive-reason-act loop, allowing multi-step research, iterative query refinement, database selection, and validation.

---

### **Behaviors Described (How Agents, Systems, Tools, & People Act)**

* **LLM Behaviors**:
  * Predicts the next most likely token based on pre-training weights, acting as pattern matchers rather than factual search engines.
  * Exhibits the **"lost in the middle" effect** when context windows expand, attending strongly to the beginning and end of long prompts while accuracy drops in the middle.
  * Suffers from hallucinations when queried on unlearned post-cutoff events or private enterprise data unless provided external context.
  * Incorporates step-by-step reasoning instructions during inference time to activate internal methodical patterns.
* **Vector Database & Search System Behaviors**:
  * Vector databases represent unstructured data as multi-dimensional arrays, placing semantically similar concepts close together in vector space.
  * Indexing algorithms (**HNSW**, **IVF**) execute **Approximate Nearest Neighbor (ANN)** search, sacrificing exact mathematical precision for massive search speed improvements.
  * Semantic search understands underlying intent and synonyms (e.g., mapping "espresso" near "coffee" instead of "house").
  * Vector retrieval experiences **retrieval failure / silent failure** when probabilistic mathematical similarity fails to retrieve the correct document chunk.
* **Agent Behaviors & Multi-Agent Systems**:
  * Agents operate in an autonomous **Perceive-Reason-Act-Observe** loop, using memory, planning, and tools to execute tasks with minimal human intervention.
  * Multi-agent coding teams mimic human software teams: an **Architect Agent** plans features, an **Implementer Agent** writes code, and a **Reviewer Agent** evaluates code and returns feedback.
  * Enterprise support agents filter customer queries, delegate tasks across specialized agents, and invoke external APIs using protocols like **MCP**.
  * In CrewAI pipelines:
    * **Categorization Agent**: Acts as a Collection Selector, operating with low max tokens (50) and low temperature (0.7) to classify user input into isolated ChromaDB collection names (`technical`, `billing`, `account`) and output enforced Pydantic JSON.
    * **Retriever Agent**: Inspects the category provided by the prior agent, invokes a custom `query_collection_tool` to query the specific isolated ChromaDB collection, and retrieves grounded context without cross-domain data pollution.
    * **Generation Agent**: Interpolates the original query, category, and retrieved ChromaDB context into a structured prompt template and invokes the LLM to generate a natural language answer in validated JSON format.
* **Human Roles & Practitioner Behaviors**:
  * Developers act as "conductors of an orchestra" rather than manual coders when guiding multi-agent workflows.
  * Developers deploy local open-source models using `vLLM` or `llama.cpp` to enforce strict data sovereignty, keep sensitive data on-premises, and fine-tune KV cache settings for cost optimization.

---

### **Flows and Processes (Step-by-Step Sequences)**

#### **Flow 1: Basic RAG Pipeline (Two-Phase)**
1. *Offline Ingestion Phase*:
   - Ingest external documents (PDFs, Word files, text).
   - Parse and split documents into smaller chunks.
   - Pass text chunks through an **Embedding Model** to generate high-dimensional numerical vector embeddings.
   - Save vector embeddings into a **Vector Database**.
2. *Online Query Phase*:
   - User submits a natural language query.
   - RAG Retriever passes the user query through the same embedding model to generate a query vector.
   - RAG Retriever performs a mathematical similarity search across the vector database.
   - Database returns top-K most semantically relevant text passages (typically 3 to 5 chunks).
   - Context block (query + retrieved chunks) is injected into the LLM context window.
   - LLM generates a grounded natural language response citing retrieved facts.

#### **Flow 2: Cache Augmented Generation (CAG) Execution**
1. *Phase 1 (Knowledge Preparation)*: Collect and format target documents to fit within the model's context window.
2. *Phase 2 (Pre-computation)*: Pass the formatted documents through the LLM in a single forward pass; transformer self-attention layers compute Key and Value matrices (**KV Cache**), which are saved to disk or memory.
3. *Phase 3 (Inference)*: User submits a query; system loads the pre-computed KV cache, appends the query to the cached state, and runs inference to generate the output without re-processing source documents.

#### **Flow 3: Fine-Tuning Process (Supervised Learning)**
1. Select a generic base LLM trained on web-scale text.
2. Collect and curate thousands of high-quality, domain-specific input-output paired examples.
3. Run additional training passes; evaluate predicted outputs against target responses using a loss function.
4. Adjust internal model weights via **backpropagation** to minimize prediction error.
5. Deploy the updated fine-tuned model for narrow, specialized inference.

#### **Flow 4: Multi-Agent CrewAI RAG Pipeline (Tutorial Implementation)**
1. *Document Indexing Setup*:
   - Read domain text files (`accounting.txt`, `billing.txt`, `technical.txt`) from `/docs` directory.
   - Loop through files and create isolated ChromaDB collections named after each file (`account`, `billing`, `technical`).
   - Generate embeddings and populate each collection.
2. *Step 1 (Query Categorization)*:
   - User query hits FastAPI endpoint.
   - **Categorization Agent** (powered by Granite 3.8B LLM, max tokens=50, temp=0.7) analyzes input query.
   - Executes task enforcing output JSON matching Pydantic `CategoryResponse` model (`technical`, `billing`, `account`).
   - Crew kicks off sequentially and extracts category string.
3. *Step 2 (Context Retrieval via Custom Tool)*:
   - **Retriever Agent** takes user query and category from Step 1.
   - Invokes `query_collection_tool` Python function.
   - Tool uses `watsonx.ai` embeddings to execute similarity search strictly within the specific ChromaDB collection matching the category.
   - Returns retrieved document context dictionary.
4. *Step 3 (Response Generation)*:
   - **Generation Agent** receives original query, category, and retrieved context from Step 2.
   - Invokes `generate_response_tool` to interpolate context and query into a watsonx prompt template.
   - Enforces output format matching Pydantic `FinalResponse` model (`category` and `response` fields).
   - Returns finalized JSON payload to the React UI frontend.

#### **Flow 5: Evolutionary Sequence of Information Retrieval**
1. *Keyword Search Era*: Literal word matching using inverted indices, TF-IDF, and BM25 ranking.
2. *Semantic Search Era*: Dense vector representations trained on text corpora to understand conceptual intent.
3. *Linear RAG Era*: Single-pass retrieval connecting vector databases to LLMs for external factual grounding.
4. *Advanced RAG Era*: Enhancing linear pipelines with query rewriting, rerankers, hybrid recall, and context compression.
5. *Agentic RAG Era*: Autonomous agents using LLMs and dynamic tools to plan multi-step retrieval, evaluate sources, and iterate adaptively.

💡 Would you like me to generate a tailored report artifact or a slide deck summarizing these decision frameworks for your team?
