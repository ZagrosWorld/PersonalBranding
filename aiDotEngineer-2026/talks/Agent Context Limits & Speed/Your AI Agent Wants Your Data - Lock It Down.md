---
title: "Your AI Agent Wants Your Data. Here's How to Lock It Down"
speaker: [Jeff Smith]
company: Oracle
date: 2026-10-31
url: https://www.youtube.com/watch?v=LnQce-eHm8k
batch: "Agent Context Limits & Speed"
format: talk (~21 min)
tags: [mcp, nl-to-sql, curated-reports, read-only-standby, deep-data-security, schema-annotation, token-optimization, oracle-ai-database]
transcript: youtube-transcript-api (timestamped)
---
Up: [[Agent Context Limits & Speed]]

# Your AI Agent Wants Your Data — Jeff Smith (Oracle)

Coverage (audit 2026-11-07): all 615 caption segments, 0:01–21:35, read end to end from the saved JSON.

## TL;DR
- Natural-language-to-SQL is "amazing, but I think it's dangerous": queries that return data can still answer the wrong question, and brute-forcing the dictionary wastes tokens ([6:46](https://youtu.be/LnQce-eHm8k?t=406)).
- **Curated reports as tools:** load existing team reports (from SharePoint or network drives) with descriptions, sample questions and parameters. Expose just two MCP tools, list reports and execute report, not 500 tools. The LLM can pick the wrong report but can't write the wrong SQL.
- Ad-hoc SQL can be switched off. With the right OAuth scope, the agent may see the SQL behind a report to learn the data model.
- DBA use case: give the agent read-only access to a Data Guard standby, not production, plus a few multi-action tools (stats collection, AWR reports) instead of 15 single-use tools.
- **Schema annotation:** a schema-info tool returns a compressed JSON dictionary (verbose, medium or slim, with filters), and generate-annotations pulls in docs from Confluence, SharePoint or PDFs.
- **Security at the database:** SSO scopes and roles flow through, and "deep data security" strips rows or columns from results per user before the agent sees them.

## The problem
"The LLMs are going to frequently run queries that look like they're returning the right data, but they're not." ([7:18](https://youtu.be/LnQce-eHm8k?t=438)). Business users "wouldn't recognize that a cross join doesn't make sense" ([6:46](https://youtu.be/LnQce-eHm8k?t=406)). Security built only into tools is bypassed as soon as someone points another tool at the database ([13:00](https://youtu.be/LnQce-eHm8k?t=780)).

## Solution architecture
```mermaid
flowchart LR
  AG[Any agent<br/>Claude, Codex, Gemini, LangChain] -->|OAuth2 via org SSO,<br/>scopes and roles| MCP[Oracle MCP server]
  MCP --> LR[list_reports / execute_report<br/>curated, parameterized SQL]
  MCP --> SI[schema info<br/>compressed JSON, slim/medium/verbose]
  MCP --> GA[generate annotations<br/>from Confluence, SharePoint, PDFs]
  MCP --> PT[Perf tool: 6 actions<br/>stats, AWR report]
  MCP -.optional, can be disabled.-> ADH[Ad-hoc SQL]
  LR --> DB[(Oracle AI Database<br/>relational + vector + graph)]
  SI --> DB
  PT --> SB[(Data Guard read-only standby)]
  DB --> DDS[Deep data security<br/>strip results per user role]
  DDS --> AG
```

## Additional source detail (audit)
- **Speaker** ([0:01](https://youtu.be/LnQce-eHm8k?t=1)–[0:30](https://youtu.be/LnQce-eHm8k?t=30), [21:02](https://youtu.be/LnQce-eHm8k?t=1262)): Jeff Smith, Oracle. His early lesson: no matter the tool, "what people want are Excel spreadsheets".
- **Single-database pitch** ([1:40](https://youtu.be/LnQce-eHm8k?t=100)–[3:20](https://youtu.be/LnQce-eHm8k?t=200)). This is vendor context: vectors are stored alongside relational data, plus graph and other data types added over "30 years", behind "a single SQL interface". The point is to avoid replicating data across "eight or nine different platforms", so one MCP server covers it all.
- **Business-user use case framing** ([5:01](https://youtu.be/LnQce-eHm8k?t=301)–[6:40](https://youtu.be/LnQce-eHm8k?t=400)): he calls it the last use case businesses take on but "the biggest return for your buck". Admins (DBAs, sysadmins, DevOps) get to try MCP first, but far more people field SVP questions like "How many widgets did we sell last month?" by building spreadsheets from BI Publisher and data marts. People never run out of questions, only time.
- **MCP apps** ([11:01](https://youtu.be/LnQce-eHm8k?t=661)–[11:10](https://youtu.be/LnQce-eHm8k?t=670)): introduced in the spec "in July". Oracle says database GUIs inside the agent are "coming later this year".
- **No staging mirror** ([12:05](https://youtu.be/LnQce-eHm8k?t=725)–[12:20](https://youtu.be/LnQce-eHm8k?t=740)): "Everyone here has a test environment that mirrors production, right? No?" That gap is why the Data Guard standby is useful.
- **Cost-based optimizer** ([13:50](https://youtu.be/LnQce-eHm8k?t=830)–[14:20](https://youtu.be/LnQce-eHm8k?t=860)): plans come from data profiles (for example, unique values per column), so fresh statistics matter.
- **Retrieve context tool** ([18:00](https://youtu.be/LnQce-eHm8k?t=1080)–[18:10](https://youtu.be/LnQce-eHm8k?t=1090)): annotations can be pulled back for AI vector search.
- **Strava demo data** ([18:30](https://youtu.be/LnQce-eHm8k?t=1110)–[19:10](https://youtu.be/LnQce-eHm8k?t=1150)): his own run and ride data mixes units of measure and time, and some columns aren't what they seem. After annotation, questions like "what kind of workout should I do next week?" get answered more easily.
- **Role example** ([20:00](https://youtu.be/LnQce-eHm8k?t=1200)–[20:20](https://youtu.be/LnQce-eHm8k?t=1220)): "Jeff is an HR manager. He's allowed to see everyone's salary", but a colleague like Tara wouldn't see them.
- **Roadmap** ([20:20](https://youtu.be/LnQce-eHm8k?t=1220)–[21:02](https://youtu.be/LnQce-eHm8k?t=1262)): skills delivered via tools, and automated RAG pipelines (CLI ingest, with snippets and vectors returned over MCP).

## Numbers
- 500 reports exposed as 2 tools rather than 500 ([9:21](https://youtu.be/LnQce-eHm8k?t=561)).
- The perf tool has "six different actions" ([13:31](https://youtu.be/LnQce-eHm8k?t=811)).
- He has about 25 years with database tools. No outcome metrics were given.

## What failed / tried first
- Free NL-to-SQL for business users: unreliable, and expensive because of dictionary brute-forcing ([7:49](https://youtu.be/LnQce-eHm8k?t=469)).
- One tool per report, or many single-use tools, "would blow out context".
- Letting agents act on production: "I don't trust an LLM to drop an index" ([11:25](https://youtu.be/LnQce-eHm8k?t=685)).

## Lessons
- Turn proven, hard-coded queries into tools; narrow the LLM to choosing and parameterizing.
- Use read-only access to a replica for investigation, with advice-only output that a human acts on.
- Group tools into a few multi-action tools with options.
- Write tribal schema knowledge (the "XHR_123" sales table) into the database as annotations. It helps humans too.
- Enforce permissions at the data layer, not in the agent or tool.

## Quotes
- "the LLM might screw up by picking the wrong report, but the LLM's not going to screw up by generating the wrong SQL" ([9:21](https://youtu.be/LnQce-eHm8k?t=561))
- "the best place to always implement security for the database is where? At the database." ([13:00](https://youtu.be/LnQce-eHm8k?t=780))
- "we can't let the poor bots suffer" ([16:36](https://youtu.be/LnQce-eHm8k?t=996))

## Tools and companies
Oracle AI Database (vectors, graph, single SQL interface), Oracle MCP server, Data Guard, AWR, the cost-based optimizer, Azure AD (SSO), MCP apps (coming "later this year"), Claude, Codex, Gemini, LangChain, Strava (his personal demo data), oracle.com/mcp.

## Q&A
None ("we don't have time for Q&A today").

## Our analysis: layered context for Mahdi
- **Reliable AI:** curated reports are the database version of LLM picks, deterministic code executes; see [[Brains vs Hands - How to Run AI Agents Safely in Production]].
- **Software factory:** list/execute meta-tools keep the tool count small, the same token argument as narrow scope in [[How Secrets Leak Through AI Agents]].
- **Personal brand:** a good contrarian line from a database veteran: "If it compiles, ship it" applied to SQL.
- **Founder:** for app analytics, expose a few vetted queries to agents and annotate the schema before allowing free SQL.
- **Caveat:** this was a vendor talk with no demo (no time).

## Key concepts
[[NL-to-SQL risk]] · [[Curated reports as tools]] · [[Deep data security]] · [[Schema annotation]] · [[Read-only replica for agents]] · [[Meta-tools]]

## Open questions
- How does deep data security handle aggregates that leak information? (not covered)
- How is report choice evaluated? (not covered)

## References
- Talk: https://www.youtube.com/watch?v=LnQce-eHm8k
- oracle.com/mcp
