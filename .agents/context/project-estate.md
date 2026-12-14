# OfficePress project estate and client continuity

Authority: the user's **2026-12-01** active-client list and an authenticated
OfficePress organization repository scan on the same date. The [2027 direction](product-direction-2027.md)
owns development priorities; the estate record does not override them.

## Active client sites

These are **user-confirmed active client sites**, not inferred from repository
push dates or an anonymous HTTP response. URLs are retained exactly as supplied.
Repository associations use the matching current organization names; the scan
does not identify the deployed commit, server configuration or feature coverage.

| App | Active client site | Associated repository | Current development direction |
|---|---|---|---|
| Resourcing | [resourcing.shoppable.ph/auth/signin](https://resourcing.shoppable.ph/auth/signin) | `officepress/operate-resourcing` | Main Rust rewrite; maintain client-used TypeScript. |
| Approvals | [approvals.shoppable.ph](https://approvals.shoppable.ph) | `officepress/operate-approvals` | Standalone new development stopped; client continuity remains required. |
| Support | [support.shoppable.ph](https://support.shoppable.ph) | `officepress/communicate-support` | Main Rust rewrite; maintain client-used TypeScript. |
| Inbox | [inbox.shoppable.ph](https://inbox.shoppable.ph) | `officepress/communicate-inbox` | New development deferred; maintain the client application. |
| Orders | [orders.shoppable.ph](https://orders.shoppable.ph) | `officepress/commerce-orders` | Premium Rust direction after main apps; maintain the client application. |
| Inventory | [ims.sp.shoppable.ph](https://ims.sp.shoppable.ph) | `officepress/commerce-inventory` | Premium Rust direction after main apps; maintain the client application. |

The supplied list says “include”; it is not an exhaustive deployment inventory.
No client data, credentials, authenticated pages or business records were read.
Reachability, uptime, paid traction and backend version were not tested.

## Repository scan

The authenticated scan returned **30 repositories: 29 private and one public**.
All 30 were non-archived, non-disabled and non-forks at capture. These flags
mean available repositories, not proof of current engineering effort, supported
releases or production use. The anonymous organization page exposed only the
public central repository, so it is insufficient for the requested scan.

The [complete repository inventory and source metadata](../references/00417-officepress-repository-estate-inventory.md)
lists every returned project, description, language, last-push timestamp and
2027 disposition; load it to locate a current repository or compare snapshots.
The older `operations-*` and `office-inbox` names in historical proof references
are retained provenance, not the current repository routing.

Keep the client estate running while the Rust app host translates current
work. A repository marked available may still be deferred or stopped for new
development. Do not archive, rename, shut down, migrate or publish an app from
this inventory alone. Additional repositories such as Factory, Marketing,
Shorts and Viber Platform have no new 2027 priority established by this scan.
