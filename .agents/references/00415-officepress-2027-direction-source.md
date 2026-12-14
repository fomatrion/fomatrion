# OfficePress 2027 direction — complete user source

Owner: [2027 product direction](../context/product-direction-2027.md). Load when
checking the exact scope, Resourcing additions, sequencing, transition or
Pipelines clarification. Authority: user messages on 2026-12-01, Asia/Manila.
Spelling and wording are retained; surrounding headings separate the messages.

The [initial raw request](../resources/officepress-2027/user-direction.md) and
[raw follow-ups](../resources/officepress-2027/user-followups.md) preserve the
source independently. The prose owners fully describe the accepted requirements:
[Resourcing](../context/resourcing.md) and [project estate](../context/project-estate.md).

## Initial request

```text
So I want to describe the officepress 2027 product directions and hopefully update the KB.

https://github.com/officepress/officepress-os
- This is what the product is now. A server container of apps (app shell) running on self hosted servers. 
- Provisions for possibly connecting to external DB, index, cache, queue, object store... but not by default
- Apps will need to be rewritten in stackpress rust. https://github.com/stackpress/rust
- Main apps will be to Resourcing, Accounting, Procurement, Content, Support, and Clients
- Premium apps will be Pipelines, Products, Orders, Inventory, Payments, Fulfillments (Commerce family). These will be finalized after the main apps are implemented
- Approval, sign will no longer be in development
- Inbox, Chat, Meet, Calendar, Drive, are deferred since Google Workspace already covers these. We will revisit these once all the other apps are implemented.
- Tables, Forms, and Context will be deferred until Drive is implementd. We will revisit these once all the other apps are implemented.
- Whiteboards, Diagrams, Designs, Graphics, UIUX is moved to the forge project (https://github.com/officepress/app-forge)
- Agent will be deferred. We will revisit these once all the other apps are implemented.

Resourcing App:
- Need additional features for time tracking, approvals, leaves (counter per personnel), announcements, user documents (including signing capabilities), and policy management (SOPs and operating manuals)
- Allow admins to customize a public job board (upload logos/css) with ability for guests to apply.
- Employee dashboard that includes: Time tracking (punching in/out), approvals, leaves, announcements, benefits (like health card id, sss id, things employees need as reference), employee documents, policies/manuals (pertaining to their role)

Transitioning:
Currently there are apps being written in stackpress-typescript and used by clients. The app shell will be a mono-repo of sorts that will translate current works in rust. So we will still need to maintain the typescript repos in the meantime.
```

## Clarification and additional source request

```text
Answers to your questions:

Should Pipelines remain in the Operate family while becoming premium, or move into Commerce with the other premium apps?
Keep Pipelines in Operate; make it premium

Also scan: https://github.com/orgs/officepress/repositories for active projects.

Active client sites include:
resourcing	https://resourcing.shoppable.ph/auth/signin
approvals	https://approvals.shoppable.ph
support	https://support.shoppable.ph
inbox	https://inbox.shoppable.ph
orders	https://orders.shoppable.ph
inventory	https://ims.sp.shoppable.ph
```

## Interpretation and supersession

- “Approval” refers to the catalogue's existing Approvals app; no new product
  name or product is introduced.
- Main and premium are development groupings, not changes to brand families.
  The explicit follow-up keeps Pipelines in Operate. No prices were selected.
- Standalone Approvals/Sign development stops while Resourcing explicitly gains
  approvals and document signing. Client-used software still needs maintenance.
- Deferrals change development sequencing, not the status of user-confirmed
  active client deployments. No shutdown or data removal was requested.
- The host becomes the Rust app container. Earlier TypeScript scaffold and
  independent-app architecture remain maintenance/reference material rather
  than prescriptions for the new Rust product.
- “Container” and “monorepo of sorts” do not specify a packaging technology or
  filesystem/crate layout. Those choices require the implementation project.
- The organization scan supports repository discovery; it cannot establish a
  deployment or feature's runtime status. See the [inventory and source bounds](00417-officepress-repository-estate-inventory.md).
