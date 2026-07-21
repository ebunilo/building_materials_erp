# ADR-005: Inventory Concurrency (Stub)

**Status:** Proposed (stub)  
**Date:** 2026-07-21

## Context

Concurrent store releases must never oversell stock. Full strategy deferred to inventory foundation stories.

## Decision (intent)

- Authoritative ledger: `InventoryTransaction`
- Default: negative stock prohibited
- Prefer `SELECT … FOR UPDATE` (or approved atomic alternative) on balance/reservation rows
- Finalize and accept this ADR when implementing inventory release

## References

- `docs/INVENTORY_RULES.md`
