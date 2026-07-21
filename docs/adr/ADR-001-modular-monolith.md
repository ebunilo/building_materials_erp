# ADR-001: Modular Monolith

**Status:** Accepted  
**Date:** 2026-07-21  
**Deciders:** Architecture baseline / owner-authorized foundation

## Context

The Iron & Building Materials ERP requires strong transactional consistency across sales, inventory, payments, and accounting. Premature microservices would complicate atomic workflows (invoice post → AR → GL; store release → stock → COGS).

## Decision

Implement the system as a **modular monolith**:

- Single deployable backend (FastAPI) and frontend (Next.js)
- Domain modules under `backend/app/modules/<domain>/`
- Modules own their tables; cross-module writes only via application service interfaces or domain events
- One primary database: PostgreSQL 16+

## Consequences

- Simpler transactions and local reasoning
- Clear module boundaries enforced by convention and review
- Extraction to services later requires an approved ADR

## References

- `docs/SYSTEM_ARCHITECTURE.md`
- `docs/PROMPT.md`
- `AGENTS.md` §54
