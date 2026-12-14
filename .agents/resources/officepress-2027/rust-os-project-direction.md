# OfficePress OS project direction

## Accepted deployment scope

OfficePress OS is a self-hosted solution with one installation per organization. The organization runs its OfficePress web apps through one Rust CLI/server monolith, sharing infrastructure and settings. Users and roles belong to that organization's installation. A multi-organization hosted SaaS service is outside the current scope.

The original request includes a browser admin for installing apps from a fixed list, managing users and shared settings including AI, and configuring a serving port or custom domain. Exact app list, compiled-app activation model, database/library choices, account/session mechanisms and TLS behavior remain spec proposals or Gaps.

## Infrastructure reuse

Predic is design inspiration for OfficePress OS infrastructure, not a dependency. OfficePress OS owns its database, outbox, job, schema, search, cache and file modules, modeled on Predic's contracts, and builds on published Stackpress crates. Owner clarification on 2026-11-27 (U09).

## Process and storage topology

OfficePress OS runs as exactly one server process per installation, covering compute and storage; no external database, cache, search, queue or object-store daemon is required. Inside that process each app has its own separate database, index, cache, queue and object-store space (like one database server hosting many databases), and the platform has its own space for users, settings and install state. Owner clarification on 2026-11-27 (U10). Confirmed defaults (U11): one embedded SQLite database per app plus a platform database; apps never open another app's spaces and interact only through commands/events; the platform enforces separation, with per-app resource limits measured later.

## Configurable backends

Embedded defaults run inside the one process; each subsystem sits behind a standard interface so an organization can move it to an external service by configuration when it outgrows one server. Apps reach the database only through `stackpress-sql` builders (SQLite by default; Postgres/MySQL adapters exist). Cache follows a Redis-like API, the queue an AMQP/RabbitMQ-like API, files an S3-like API, and search an OfficePress-owned interface. Embedded implementations are proved first; external adapters and dual-backend testing come later. Owner direction on 2026-11-27 (U12).

## Deferred Devagent scope

Retain the Forge-inspired Devagent concept and research. The user explicitly deferred Devagent toward the end, including previewing changed Rust code. Its implementation, execution environment and preview process model do not block the core platform. No additional process, runtime-loading mechanism or security exception is accepted by this deferral. Shared AI settings remain part of the original core request.

## Provenance and routing

- Current user request and confirmation on 2026-11-27, preserved in the [spec brief](../specs/00001-officepress-os-app-and-access-management/brief.md) and [clarification source](../resources/2026-11-27-monolith-research/user-clarification-organization-devagent.md).
- [Decision ledger](../specs/00001-officepress-os-app-and-access-management/decisions.md): U07/U08 and the G04/G11 dispositions; load for exact status and remaining decisions.
- [Research/spec index](../specs/00001-officepress-os-app-and-access-management/index.md): load for proposed implementation and detailed source notes. Research from Forge, Predic, PocketBase and Stackpress is not automatically accepted architecture here.
