# ADR-010: Backup and Recovery (Stub)

**Status:** Proposed (stub)  
**Date:** 2026-07-21

## Context

NFR targets: RPO ≤ 24h, RTO ≤ 4h initially. Backups must not live only on the application server.

## Decision (intent)

- PostgreSQL: nightly full backups; WAL archiving where practical
- File storage: daily incremental + weekly full
- Copy backups to a physically separate location
- Finalize runbooks and automation in ops/hardening stories

## References

- `docs/NON_FUNCTIONAL_REQUIREMENTS.md`
