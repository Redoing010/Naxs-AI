# Work Breakdown Structure (Detailed)

This WBS expands the high-level plan into actionable work packages. Each item should be tagged in the issue tracker with `wbs:<id>`.

## A. Planning & Governance
- **A1.1 Requirement Discovery** – Capture research assistant use-cases and success metrics.
- **A1.2 Architecture Review** – Validate decoupled layering, identify dependency constraints.
- **A1.3 Milestone Alignment** – Finalise M0–M4 scope and exit criteria.
- **A2.1 Audit Framework** – Define traceability, retention, and evidence chain policies.
- **A2.2 Security Baseline** – Draft IAM matrix, data classification, incident response runbook.
- **A2.3 Quality Strategy** – Establish testing pyramid, data replay cadence, approval workflow.

## B. Data Platform
- **B1.1 Trading Calendar Loader** – Scheduled job to fetch & persist exchange calendars.
- **B1.2 Market Data Ingestion** – Incremental price/volume pipeline with idempotent storage.
- **B1.3 Fundamental Data Loader** – Handle periodic financial statements & metadata.
- **B2.1 Standardisation Services** – Apply schema contracts, timezone/adjustment logic.
- **B2.2 Data Quality Suite** – Missing values, outliers, cross-dataset checks, reporting.
- **B2.3 Version Management** – Snapshot tagging, lineage metadata, replay scripts.
- **B3.1 Storage Architecture** – Partitioned Parquet with warm/cold tiers.
- **B3.2 Traceable Snapshots** – Embed `trace_id` in job outputs.
- **B3.3 QLib Bundle Exporter** – Prepare factor-ready bundles.

## C. Factor & Strategy Core
- **C1.1 Factor Metadata Registry** – Author FactorSpec templates and lifecycle docs.
- **C1.2 Factor Registration API** – Provide registration and dependency validation service.
- **C1.3 Dependency Visualisation** – Generate DAGs for factor relationships.
- **C2.1 Batch Compute Engine** – Vectorised factor computation with window caching.
- **C2.2 Intermediate Storage** – Feature store layout and retention policy.
- **C2.3 Telemetry & Alerting** – Track compute duration, freshness, errors.
- **C3.1 Contribution Analysis** – Output per-stock and portfolio-level contributions.
- **C3.2 Statistical Diagnostics** – Provide IC, t-stats, cross-sectional regressions.
- **C3.3 Reporting Templates** – Generate summary notebooks and dashboards.

## D. Backtesting & Evaluation
- **D1.1 StrategySpec Definition** – Document constraints, objectives, scoring functions.
- **D1.2 Constraint Engine** – Implement holdings limits, turnover caps, risk budgets.
- **D1.3 Score Aggregator** – Combine factor scores with preference weighting.
- **D2.1 Execution Simulator** – Model fills, slippage, transaction costs.
- **D2.2 Scheduling Engine** – Event-driven orchestration for rebalance frequencies.
- **D2.3 Result Persistence** – Store runs with parameters & metrics for replay.
- **D3.1 Performance Metrics Service** – Annualised return, Sharpe, drawdown, etc.
- **D3.2 Experiment Manager** – Baseline vs candidate A/B tracking.
- **D3.3 Visual Analytics** – Charting templates for performance review.

## E. Agent Orchestration
- **E1.1 Intent Parser** – Map natural language to goal specification.
- **E1.2 Task Graph Builder** – Translate goals into executable DAGs using DSL.
- **E1.3 Dependency Resolver** – Validate data availability and compute readiness.
- **E2.1 Execution Runtime** – Manage retries, timeouts, circuit breakers.
- **E2.2 Job Tracker** – Persist node states, support resume/replay.
- **E2.3 Observability Hooks** – Emit metrics and traces for each node.
- **E3.1 Result Aggregator** – Collect outputs from quant core components.
- **E3.2 LLM Prompt Templates** – Structured prompts for consistent reporting.
- **E3.3 Compliance Guardrails** – Ensure disclaimers and risk warnings present.

## F. Reporting & Experience
- **F1.1 Template Library** – Markdown/HTML templates with evidence placeholders.
- **F1.2 Rendering Service** – Convert templates to PDF/HTML bundles.
- **F1.3 Evidence Chain Builder** – Link charts/tables to snapshot IDs.
- **F2.1 UI Dashboard** – Display portfolios, charts, and explanations.
- **F2.2 Interaction Controls** – Provide filtering, drill-down, export options.
- **F2.3 Risk Notification** – Highlight drawdowns, compliance warnings.
- **F3.1 Disclaimer Service** – Auto-insert mandatory compliance text.
- **F3.2 Content Filter** – Detect hallucinations/sensitive wording.
- **F3.3 Reviewer Workflow** – Optional human-in-the-loop approval.

## G. Feedback & Personalisation
- **G1.1 Feedback API** – Capture ratings, comments, interaction logs.
- **G1.2 Event Ingestion** – Stream implicit signals (clicks, dwell time).
- **G1.3 Data Warehouse Sync** – Persist feedback for offline analysis.
- **G2.1 Preference Model** – Build risk/industry/holding period profiles.
- **G2.2 Segmentation Engine** – Group similar investors.
- **G2.3 Storage Schema** – Define persistence model for profiles.
- **G3.1 Weight Update Service** – Bayesian/online learning for factor weights.
- **G3.2 Bandit Recommender** – Multi-armed bandit for strategy suggestions.
- **G3.3 Drift Monitor** – Detect distribution shifts & trigger retraining/backtests.

## H. Platform Engineering & Operations
- **H1.1 Infrastructure Provisioning** – Terraform/ROS templates for ECS/OSS/RDS/etc.
- **H1.2 Network & Security** – VPC layout, security groups, WAF/SLB configuration.
- **H1.3 Storage Management** – Tiering policies, backup schedules.
- **H2.1 Observability Stack** – OpenTelemetry collectors, dashboards, alerts.
- **H2.2 Audit Pipeline** – Centralise logs, maintain retention & searchability.
- **H2.3 Reliability Testing** – Chaos drills, failover simulations.
- **H3.1 CI/CD Pipeline** – Linting, testing, deployment automation.
- **H3.2 Test Harnesses** – Unit/integration/e2e orchestrations.
- **H3.3 Replay Toolkit** – Deterministic replay for data & strategy runs.

Update progress columns in the project management tool weekly with references to these work packages.
