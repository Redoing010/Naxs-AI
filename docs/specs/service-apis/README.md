# Service API Specifications

API contracts for inter-service communication live in this directory. Each spec must provide:

- Protocol description (REST/gRPC/WebSocket/SSE).
- Authentication and authorization requirements.
- Request/response models referencing shared contracts.
- Error taxonomy with retry/idempotency guidance.

Specs are grouped by module (e.g., `market-api.yaml`, `agent-orchestrator.yaml`).
