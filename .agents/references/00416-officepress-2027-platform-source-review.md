# OfficePress 2027 platform source review

Owner: [2027 direction](../context/product-direction-2027.md). Load before Rust
platform work or comparing the current request with historical OS/Forge/TS
contracts. Reviewed on 2026-12-01; source snapshots are documentation, not a new
build, test, security, migration or deployment receipt.

## Source selection and divergence

- Latest authority is the user's [complete December direction](00415-officepress-2027-direction-source.md).
- Authenticated remote `officepress/officepress-os` main was
  `6066c9dedc949de4e0b65c1768ca34a5ac87c851`. Its README is only `# office-os` /
  `Office Operating System`. `.agents/context/officepress-os.md` retains the
  October independent-app/OAuth and TypeScript scaffold direction. Its
  `.agents/context/project-direction.md` path does not exist at that revision.
  Do not import those older prescriptions as the new Rust host specification.
- The separate local Rust OS checkout at
  `/Users/cblanquera/server/projects/officepress/rust/officepress-os` has HEAD
  `d32d054779c8d34e06331d46f30a6a387a95677c`. Its accepted
  `.agents/context/project-direction.md` is byte-consistent with that HEAD;
  the complete snapshot is below. Other working files there are dirty and were
  not edited, imported or treated as accepted evidence. This local revision
  is not claimed to equal remote main.
- Authenticated `stackpress/rust` main was
  `a1e0cf39355a11388167161266be8d36506b93ad`; its complete current direction is
  retained below. The existing November source imports remain dated history.
- Authenticated `officepress/app-forge` main was
  `f3bccd155019b25c34b6c12fc1a693667aa5889e`. Only its opening authority and
  complete current identity section are relevant here and retained below;
  unrelated implementation slices, commercial plans and future tools were not
  re-ingested. Creative-tool work stays in Forge; its desktop child-process
  hosting does not select the server-host topology for OfficePress OS.
- Anonymous browser access returned 404 for the two private application repos;
  authenticated GitHub metadata/content APIs supplied the remote checks. The
  organization inventory covers all returned pages, not just the public site.

## Source preservation

The [source manifest and hashes](../resources/officepress-2027/source-manifest.json)
identify bounded non-code snapshots and the metadata query. Source code remains
in its authoritative repositories; no code archive, repository mirror or
upstream write was made. All snapshots below are locally readable; source links
inside fenced text are provenance rather than required retrieval dependencies.

## Accepted local Rust OS direction — complete snapshot

```markdown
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
```

## Stackpress Rust project direction — complete snapshot

```markdown
# Stackpress Rust project direction

Authority: current source/manifests, accepted owner decisions and verified receipts, as routed by [source catalog](source-catalog.md). [Source structure](source-structure.md) records the implemented workspace, features and public namespace.

## Identity and architecture

Stackpress is one Rust monorepo with independent libraries, a root `stackpress` facade and explicitly composed framework plugins. Retain the understandable event/config/plugin architecture while using idiomatic Rust; repository/npm boundaries and JavaScript syntax do not dictate Rust abstractions. Readability requires deliberate responsibility boundaries, consistent patterns, Rustdoc and explanatory comments.

The foundation is `stackpress-lib`. Convenient imports use valid Rust identifiers, such as `stackpress::sql_mysql` and `stackpress::framework_admin`; independent crate use remains possible. The facade's default selects only the foundation among Stackpress dependencies. Public exports and Cargo features make code available; runtime registration remains explicit.

Named capabilities share caller-owned, independently constructible request/response values across direct/in-process, CLI and HTTP entry points. The server supplies typed layered config, services, startup and a general `request → selected operation → response` lifecycle with `error` handling. Nested dispatch remains raw. Prioritized listeners are all-matching, sequential, and cooperative: `Flow::Abort` is the Rust abort signal, and equal priorities use registration order. See [runtime and portability](runtime-and-portability.md) for finalization and error behavior.

## Plugin and source-port contract

A registration function is the essential plugin contract. A plugin can be one module/file; reusable plugin crates may choose their library entry path. `events/`, `pages/`, `views/` and `tests/` are optional organization. No class, mandatory trait or directory scaffold is required. The [blog](../../examples/blog/README.md) demonstrates separately compiled plugin crates.

Plugins are selected before compilation; disabling one requires rebuild/redeploy. The host validates selected plugin IDs and declared dependency presence/order, preserves the application's order and freezes registrations at build. Enabled plugins share a process; crate boundaries do not provide crash isolation or reverse stored data/migrations on removal.

Preserve the original framework behavior (G42/G43). Duplicate route/event handlers are intentional: all matching listeners run by priority/FIFO until abort. App and plugin authors own route inventories and each process's protection; configured session/API/CSRF mechanisms do not imply an added global default-deny policy. Missing configuration follows each constituent's source activation rules. Do not add hardening, different security semantics or substitutes without an accepted decision. [Named source-port exceptions](runtime-and-portability.md#accepted-source-port-exceptions) are bounded changes, not permission to redesign adjacent behavior.

## Generation and models

The native Idea parser is implemented at [crates/idea/idea-parser](../../crates/idea/idea-parser/PROVENANCE.md), extracted and repaired from the recorded Rust parser core. Node/N-API distribution is separate and is not a Cargo dependency. Assess and extend this implementation before proposing another parser.

Idea composition and app-owned generation run before final application compilation. Framework packages ship their original `.idea` sources. Apps import, extend and generate the model families consumed by session/API/admin/aggregate plugins. No premade `framework-models` package or stock Profile/Auth/Application/Session family remains (G59). Use [runtime generation contracts](runtime-and-portability.md#generation-and-application-owned-families) for package imports and `register_with`.

## UI, targets and databases

Leptos supplies shared components and separate SSR, hydrate and CSR artifacts. `stackpress-leptos` is independently usable; `framework-view` adds page contracts and optional host adapters. Share applicable validation, contracts, UI and operation source across web and installed targets, isolating native/execution-host differences in adapters. Browser WASM receives deliberately public snapshots, without server secrets or database access.

Tauri remains the selected installed-app host and `examples/profile-ui/native` retains its native proof. The release blog is web-only: desktop packaging is deferred and MCP/`stackpress-ai` is unsupported, with original MCP config retained as reference (G52). Native/browser builds and Chromium proofs do not establish installed mobile/desktop acceptance. No offline persistence/synchronization promise follows from shared source.

The implemented database engines are MySQL, PostgreSQL and SQLite. Native adapter crates use SQLx; SQLite supplies the file-based option. PGlite is not required and no connector is planned (G46). Keep independent SQL contracts distinct from framework-generated persistence, migration tooling and source-order schema setup.

## Delivery and contributor rules

The 23 release packages use lockstep `0.2.1` beta manifests, edition 2024 and MSRV 1.96. See [release and licensing](release-and-licensing.md) for the 11/12 licence split, attribution and release checks. Publication remains an owner action.

Use [Rust style](rust-code-style.md), [testing and quality](testing-and-quality.md), [programming](../workflows/rust-programming.md) and [coordinated development](../workflows/coordinated-crate-development.md). Preserve unrelated changes; commits, pushes, deployment, publication and KB MCP publishing require explicit authorization. Development listeners use an available session installation of devmetrics.

Historical intent, rejected frontend recommendations and resolved setup questions are preserved in [the preimplementation direction and runtime reference](../references/00042-preimplementation-direction-runtime.md); load it only when auditing earlier rationale. Current claims come from this context and its linked source.
```

## App Forge authority and current identity — bounded excerpt

```markdown
# App Forge project direction

Authority: the user's 2026-11-13 brief, preserved verbatim as Raw Source in [the project brief](../resources/prompts/2026-11-13-app-forge-project-brief.md), plus the repository README line "A desktop container for productivity software" (git `a13d085`, remote `https://github.com/officepress/app-forge.git`). Statements under "Accepted direction" are the user's product intent. Statements under "Observed today" are agent-added clarification from a shallow source scan on 2026-11-13; they describe the current TypeScript apps, not the ports. Nothing here is an implementation or acceptance receipt.

## Current product and identity direction — 2026-11-16

Imported at the user's request from the updated central OfficePress KB. The complete [Files and Forge identity revision](../references/00031-officepress-files-forge-revision.md), [creative direction](creative-direction.md) and [exact source snapshots](../resources/officepress-import/2026-11-16/manifest.json) preserve authority and provenance. This newer direction supersedes older family/shell identity statements below and assumption A-05 in frozen spec 00001; dated receipts remain historical evidence.

- App Forge brings Designs, UIUX, Graphics, Whiteboards and Diagrams into one project. Layers (Canva-like composition), Models (3D), Films (video), Waves (audio), Photos (Photoshop-like/JPEG editing) and Slides are planned additions; supplied marks do not make them implemented.
- The shell is a Files product: purple `#6A3BE4`, raised hammer and anvil. The creative tools belong to Forge: rose `#D23F6F`. Context remains Files and was removed from the shell in spec 00022. The bundled catalogue still contains Graphics, Designs and UIUX.
- Existing Stackpress Rust architecture and implementation receipts below remain authoritative locally. The central KB's snapshots of this project's older KB are historical copies, not newer implementation decisions.

```

## Intersection dispositions

- The central product/promise/catalogue now routes 2027 scope; older full
  descriptions, family marks and design assets retain their meanings/history.
- The TypeScript handbook, scaffolding guide, implementation contract, reusable
  proof owner and root contributor guidance are explicitly scoped to continuing
  TS maintenance. They do not impose 0.10.8, Yarn, Reactus, PGlite or restart-only
  runtime activation on Rust. Rust's compiled plugin selection and OS app-level
  activation are different contracts; consult the OS implementation project.
- Historical proof/spec receipts and source imports remain unchanged; they
  describe their own dates, scopes and acceptance states. The new roadmap does
  not retroactively turn them into Rust proof evidence or invalidate their
  reusable behavior requirements.
- The standalone Agent app is deferred. That does not itself cancel the OS
  context's shared AI settings or select new AI features. App-specific settings,
  identity, migration, packaging and cutover contracts remain project-owned.

## Ingestion verification

The complete source request, clarification, six client URLs and all 30 returned
repositories are routed locally. All 37 prior catalogue descriptions remain;
six main and six premium entries match the accepted direction. New context and
reference files stay below 200 lines. Original OfficePress/Stackpress source
recovery and kit-mirror checks pass. The supplemental-resource guard verifies
seven archived files and complete reference copies of the five Markdown inputs;
negative checks reject altered archives and incomplete reference copies.

Workspace validation still reports the same 31 pre-existing missing historical
proof-receipt links, with no new errors or warnings. Application proofs were not
rerun for this documentation/source-integrity update. No MCP indexing, website
update, repository publication or upstream change was performed.
