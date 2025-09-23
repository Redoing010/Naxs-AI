# Test Suite Structure

The testing pyramid will follow these conventions:

- `tests/unit/`: Component-level tests isolated from external services.
- `tests/integration/`: Module interactions (e.g., data → factor → backtest).
- `tests/e2e/`: Full conversational flows using fixed data snapshots.

Each directory should include fixtures referencing dataset versions and trace IDs. CI jobs must run unit tests on every commit and integration/e2e suites on merge branches.
