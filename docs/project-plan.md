# NAXS Delivery Plan

This plan operationalises the architectural blueprint and milestone roadmap for the NAXS quantitative research assistant.

## Objectives & Closed Loop
- Provide an end-to-end assistant covering **LLM intent → data prep → factor selection → backtest → report → feedback → adaptive learning**.
- Maintain traceability via `trace_id` across all stages to support auditability and replays.

## Milestones
### M0 – Data Foundation (Weeks 1-2)
- Trading calendar ingestion, market/basic data extraction, schema + dictionary baselines, DQ pipeline, QLib bundle export.
- Exit Criteria: replay for a reference date matches baseline; DQ report published automatically.

### M1 – Factors & Backtesting (Weeks 3-4)
- Establish FactorSpec registry with 10-15 core factors, implement scoring strategies, run configurable backtests, produce experiment snapshots.
- Exit Criteria: Automated IC/IR reports, backtest runtime SLO met, reproducible experiment metadata stored.

### M2 – Agent & Reporting (Weeks 5-6)
- Implement Planner/Executor/Reporter trio with task graph DSL, resilience features, and LLM templated reporting.
- Exit Criteria: Full conversation-to-report flow validated on staging dataset; reports embed evidence chains.

### M3 – Feedback Loop (Weeks 7-8)
- Capture explicit/implicit feedback, build user preference profiles, deploy adaptive weighting and multi-armed bandit recommendation.
- Exit Criteria: Feedback events update strategy weights with observability dashboards; A/B panel supports replay.

### M4 – Production Hardening (Weeks 9-10)
- Add auth/limit/audit controls, observability stack, alerting playbooks, canary deployment automation.
- Exit Criteria: P95 latency <800ms for metadata APIs, audit logs retained 180 days, canary rollback rehearsed.

## Work Breakdown Structure (Summary)
Refer to `docs/wbs.md` for full table. High-level tracks include:
- Planning & Governance
- Data Platform
- Factor & Strategy Core
- Agent Orchestration
- Reporting & Experience
- Feedback & Personalisation
- Platform Engineering & Operations

## Engineering Guardrails
- Contracts must be documented before implementation.
- Testing pyramid enforced (unit → integration → e2e → data replay).
- Observability instrumentation mandatory for long-running jobs.

This document should be revisited at the start of every iteration and updated with progress notes and risk adjustments.
