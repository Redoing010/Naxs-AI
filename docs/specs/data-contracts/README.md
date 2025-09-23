# Data Contracts

This folder stores versioned schemas and dictionaries describing every dataset consumed by the NAXS assistant.

## Structure
- `schema.md`: canonical schema definitions including field names, data types, frequency, timezone and adjustment flags.
- `data-dictionary.md`: business semantics and lineage for each field.
- `snapshots/`: JSON/YAML snapshots of published contracts.

## Contribution Workflow
1. Propose schema updates via an RFC issue referencing impacted modules.
2. Run data replay tests to validate compatibility with historical backtests.
3. Update the contract files and bump the semantic version.
4. Notify downstream consumers through the weekly architecture review.
