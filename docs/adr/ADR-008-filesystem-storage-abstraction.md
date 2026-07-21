# ADR-008: Filesystem Storage Abstraction

**Status:** Accepted  
**Date:** 2026-07-21

## Context

Documents and attachments must live on durable storage with metadata in PostgreSQL. Raw disk paths must never be exposed to clients.

## Decision

- Production root: `/srv/erp/storage` (Docker volume in local/dev)
- Access only via a storage service that assigns internal file IDs, validates type/size, stores checksums, and enforces ACLs
- Metadata table (`stored_files`) introduced with document stories
- Abstraction designed so S3-compatible backends can replace filesystem later without changing business modules

## References

- `docs/SYSTEM_ARCHITECTURE.md`
- `docs/NON_FUNCTIONAL_REQUIREMENTS.md`
