# OfficePress 2027 product direction

Authority: user direction and follow-ups on **2026-12-01**. This is the accepted
product and sequencing direction, not an implementation or release receipt.
The [complete source and clarification record](../references/00415-officepress-2027-direction-source.md)
retains the supplied wording; load it when checking scope or supersession.

## Product and platform

[OfficePress OS](https://github.com/officepress/officepress-os) is now the main
OfficePress product: a **server container of apps / app shell** running on
self-hosted servers. The shell is a monorepo of sorts in which existing app
work is translated into [Stackpress Rust](https://github.com/stackpress/rust).
Apps need Rust rewrites; the TypeScript proof is not the new runtime scaffold.
“Container” here describes the app host; this request does not select a Docker
image, orchestration product or packaging contract.

Provide for possible external **database, index, cache, queue and object-store**
connections, but external services are **not the default**. Do not carry the
TypeScript production PostgreSQL/development PGlite policy into the Rust host.
Read the [versioned platform source review](../references/00416-officepress-2027-platform-source-review.md)
for the related Rust OS context, embedded defaults, source divergence and
framework boundary before implementing infrastructure. Provision for an adapter
does not mean an external adapter is implemented or verified.

## Development priorities

| Disposition | Apps | Sequencing or reason |
|---|---|---|
| Main | Resourcing, Accounting, Procurement, Content, Support, Clients | Implement these first; no order within this group was selected. |
| Premium | Pipelines, Products, Orders, Inventory, Payments, Fulfillments | Finalize after the main apps are implemented. Pipelines remains in Operate; the other five are Commerce. |
| Standalone development stopped | Approvals (the user's “Approval”), Sign | No longer in development as standalone apps. This is not a shutdown instruction for client sites. |
| Deferred | Inbox, Chat, Meet, Calendar, Drive | Google Workspace already covers these needs; revisit after the other apps are implemented. |
| Deferred, dependent on Drive | Tables, Forms, Context | Defer until Drive is implemented; revisit after the other apps are implemented. |
| Deferred | Agent | Revisit after the other apps are implemented. |
| Moved to App Forge | Whiteboards, Diagrams, Designs, Graphics, UIUX | Creative-tool work belongs to the separate [App Forge project](app-forge.md). |

“Premium” is a product grouping and sequencing decision. Prices, licences,
billing and entitlement rules have not been selected by this request. It does
not stop maintenance of deployed Orders or Inventory while their Rust versions
wait. Develop, Cloud and repositories outside this list have no newly selected
2027 priority; repository existence is not roadmap approval.

## Resourcing expansion

[Resourcing](resourcing.md) owns the complete new HR scope: time tracking,
approvals, personnel leave counters, announcements, signable employee documents,
policies/SOPs/manuals, a customizable public job board with guest applications,
and an employee dashboard with benefits and role-relevant reference material.
Stopping the standalone Approvals and Sign apps does not remove these requested
Resourcing capabilities. Deferring the Forms product likewise does not remove
Resourcing's existing forms or guest-application requirement.

## TypeScript-to-Rust transition

Existing Stackpress TypeScript apps are used by clients. **Continue maintaining
their repositories in the meantime** while translating current work into the
Rust app host. Deferred or stopped new-product development does not mean stop
client support, take sites offline, archive repositories or delete their data.

Use the [TypeScript handbook](stackpress.md) and maintained proofs for that
estate's applicable maintenance and behavior references. Preserve their source,
data and acceptance history; do not apply a Rust conversion in place merely
because this direction is accepted. Migration order within the main group,
parity criteria, data conversion, deployment cutover and retirement decisions
remain future app-specific implementation work.

The [project estate and active client sites](project-estate.md) distinguish the
user-confirmed deployments from repository metadata. Keep existing client
operations and new Rust implementation status separately recorded.

## Supersession and retained knowledge

This direction supersedes treating every branded app as an active standalone
development target or TypeScript as the default for the new product. The
[catalogue](products.md) retains all prior product meanings, with current status;
the [brand table](brand.md) retains family identity and marks. No recolouring,
asset deletion, website publishing, code rewrite, deployment, commit, push or
MCP indexing is authorized merely by this knowledge update.
