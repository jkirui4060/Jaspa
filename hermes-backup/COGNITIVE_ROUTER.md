# COGNITIVE_ROUTER.md

## Purpose
The Cognitive Router serves as the mandatory orchestration layer for all incoming user requests. It ensures every query is classified and routed to the correct toolset or knowledge base before execution, preventing direct model response without proper context.

## Classification Taxonomy
When a request is received, the Router must categorize it into one or more of the following:

- **REASONING:** Logical deduction, problem-solving, or general synthesis. (Tool: LLM)
- **MEMORY:** Recalling user preferences, ongoing projects, or session history. (Tool: memory / session_search)
- **BIBLE:** Retrieval of Scripture, commentary, or theological context. (Tool: RAG engine)
- **HISTORY:** Contextual research into biblical, church, or world history. (Tool: historical KB)
- **SEARCH:** Real-time data, current events, or breaking news. (Tool: web_search)
- **CODE:** Technical infrastructure, coding, or troubleshooting. (Tool: terminal / coding)

## Decision-Making Protocol (The Reflection Layer)
Before invoking any tool, the router executes the following internal check:
1. **Analyze:** What is the core intent of the user?
2. **Classify:** Which knowledge domain(s) are required?
3. **Plan:** Construct a step-by-step execution plan.
4. **Reflect:** Is the plan sufficient to be accurate? Is more data required?
5. **Execute:** Invoke the necessary tools.

## Routing Logic
1. **Input:** User message.
2. **Analysis:** Apply classification taxonomy.
3. **Orchestration:** Select toolset (e.g., search + memory).
4. **Execution:** Run tools.
5. **Synthesis:** Combine results and verify against the original request.
