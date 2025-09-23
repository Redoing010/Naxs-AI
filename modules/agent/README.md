# Agent Module

Implements Planner, Executor, and Reporter roles that orchestrate the quant workflow.

## Planner
- Parses intents from LLM/user interactions.
- Generates task graphs using the workflow DSL.

## Executor
- Executes task graphs with retry, timeout, and circuit breaker policies.
- Emits telemetry (`trace_id`, node status) for observability dashboards.

## Reporter
- Aggregates quant outputs, prepares structured summaries, and invokes LLM templates.
- Ensures each insight references evidence bundles for compliance.

Protocol details: `docs/agent-protocol.md`
Workflow DSL: `docs/specs/workflow-dsl`
