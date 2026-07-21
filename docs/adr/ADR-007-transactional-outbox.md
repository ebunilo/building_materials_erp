# ADR-007: Transactional Outbox

**Status:** Accepted  
**Date:** 2026-07-21

## Context

Critical events (payments, accounting, inventory, delivery) must not be lost if the process crashes after commit but before publish.

## Decision

- Within the same DB transaction: write business data + `outbox_events` row
- After commit: Celery publisher drains pending outbox → Redis → consumers
- Consumers idempotent on `event_id`
- Full publisher/consumer/DLQ implemented in `ERP-TECH-E03-*` stories; table introduced then

## Consequences

- Never publish critical events with fire-and-forget before commit
- Redis is not the system of record for events

## References

- `docs/DOMAIN_EVENTS.md`
