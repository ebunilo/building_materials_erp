# ADR-003: Celery Worker Architecture

**Status:** Accepted  
**Date:** 2026-07-21

## Context

Background work is required for notifications, outbox publishing, scheduled reports, and retries. Critical financial consistency must not depend on unreliable async execution alone.

## Decision

- **Broker / result backend:** Redis (dedicated DBs: cache=0, broker=1, results=2)
- **Workers:** Celery worker + Celery Beat
- **Critical domain events:** Transactional outbox (see ADR-007); publisher task drains outbox after commit
- Non-critical tasks (email, alerts) may be enqueued directly with idempotent handlers

## Consequences

- Compose services: `worker`, `beat`
- Consumers must be idempotent
- DLQ / failed-task handling implemented with outbox story (`ERP-TECH-E03-*`)

## References

- `docs/DOMAIN_EVENTS.md`
- `docs/SYSTEM_ARCHITECTURE.md`
