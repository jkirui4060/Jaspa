# COGNITIVE_ROUTER_V2.md

## 1. Core Architecture
The Cognitive Router is the centralized orchestration framework for all user requests. It treats every capability as an independent **Knowledge Provider** or **Action Tool** accessible through a standardized interface.

## 2. Components
### A. Classification & Planning (The Orchestrator)
- **Intent Classifier:** Maps user input to one or more domains.
- **Planner:** Generates a DAG (Directed Acyclic Graph) of tasks based on intent.
- **Confidence Scorer:** Assigns a 0.0-1.0 confidence score for each step.

### B. Plugin Architecture (Knowledge Engine)
All capabilities reside in `~/knowledge/`:
- `bible/`, `history/`, `church/`, `cybersecurity/`, `ai/`, `personal/`.
- Every provider must expose:
  - `query(input, context)`
  - `metadata()` (capabilities, confidence thresholds)

### C. Execution Engine
- **Tool Registry:** Manages discovery of available providers.
- **Executor:** Runs the plan DAG.
- **Trace Logger:** Records execution path (Intent -> Plan -> Tool -> Result -> Reflection -> Confidence) to `~/.hermes/logs/execution.trace`.

### D. Reflection & Synthesis
- **Reflection Layer:** Inspects results for sufficiency, accuracy, and confidence.
- **Result Merger:** Consolidates outputs into a final, coherent response.

## 3. Implementation Steps
1. **Initialize Directory Structure:** Create `~/knowledge/` and its subdirectories.
2. **Define Provider Interface:** Create a base class/standard for all knowledge providers.
3. **Build Router Core:** Implement the classification and planning loop.
4. **Build Tracer:** Implement logging for execution tracing.
5. **Develop Unit Tests:** Define test cases for request routing decisions.
