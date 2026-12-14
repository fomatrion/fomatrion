# OfficePress product catalogue

The retained brand catalogue describes 37 identities: 35 marked products across Communicate, Files, Forge, Operate and Commerce, plus Develop and Cloud as unassigned platform apps. The 2026-11-16 user direction adds the App Forge shell and six planned creative tools, and the supplied design splits Create into Files and Forge. The original 23 product descriptions come from the user's earlier notes; seven descriptions and the Clients/Content family corrections come from the user's 2026-10-13 directions. Those corrections supersede the older family lists in the preserved UI guidelines and logo catalogue for Clients and Content. These descriptions establish intended product meaning, not implemented or deployed capability.

The [2027 product direction](product-direction-2027.md) supersedes treating this
identity catalogue as an active standalone-app roadmap. OfficePress OS is the
Rust server app host. Status below concerns new development; continue maintaining
client-used TypeScript apps under the [estate continuity record](project-estate.md).
[Resourcing requirements](resourcing.md) own its expanded main-app scope.

## Communicate

| Product | Primary purpose | 2027 disposition |
|---|---|---|
| Inbox | Small-team email and workflow through Inbox, Chat and Board views; existing POP3/SMTP accounts and a tenant-isolated local message store. | Deferred; revisit after other apps |
| Chat | Internal communication with channels, group discussions, media, plugins, bots, app integrations and agent collaboration. | Deferred; revisit after other apps |
| Meet | Live video meetings and calls, connected to Calendar invitations. | Deferred; revisit after other apps |
| Calendar | Scheduling, meeting invitations, events with registration and availability sharing for meeting requests. | Deferred; revisit after other apps |
| Support | Team handling of customer conversations from email, Facebook Messenger and WhatsApp, through resolution and closure. | Main Rust rewrite |
| Agent | A personal workspace for setting up and working with AI agents. | Deferred; revisit after other apps |
| Clients | Client profiles, leads, assignments and relationship workflows in records and a board. | Main Rust rewrite |

## Files

| Product | Primary purpose | 2027 disposition |
|---|---|---|
| Drive | Explorer for personal and app-managed files; supported files open in relevant Productivity apps, and other apps can register files. | Deferred; revisit after other apps |
| Tables | SQL-native grid over PostgreSQL, with database/schema navigation, typed editing, views, imports/CSV exports, live activity and governed MCP access. | Deferred until Drive; revisit after other apps |
| Forms | Dynamic forms and templates with submission, response and generated-file workflows. | Deferred until Drive; revisit after other apps |
| Context (`create-context`) | Turn an idea into a verified, versionable knowledge base through AI research, explicit gap resolution and experiments; freeze confirmed knowledge and share it as a file or live knowledge service. | Deferred until Drive; revisit after other apps |
| Forge (`app-forge`) | Desktop studio shell and marketplace bringing the creative tools together, with shared providers, skills and context; built with Stackpress Rust. | Separate creative-tool shell/project |

## Forge

Whiteboards, Diagrams, Designs, Graphics and UIUX are moved to the separate App Forge project under the 2027 direction. These tools are included in the App Forge direction. The last six are explicitly planned; marks and descriptions are not implementation receipts.

| Product | Primary purpose | 2027 disposition |
|---|---|---|
| Whiteboards | Freeform drawing for quick visual thinking. | Moved to App Forge |
| Diagrams | Structured process, system and relationship diagrams. | Moved to App Forge |
| UIUX (`create-uiux`) | Turn plain-language app ideas into editable, clickable black-and-white wireframes focused on form and function, with canvas and device previews, direct edits and annotated feedback. | Moved to App Forge |
| Designs (`create-designs`) | Produce polished visual work from curated styles on an editable canvas, from graphics and slides to websites and app screens; support interactive previews, builder handoff and design-to-build checking. | Moved to App Forge |
| Graphics (`create-graphics`) | Edit vector-like shapes and text alongside pixels and layered effects, saving editable work inside an ordinary viewable PNG and exporting flat copies when needed. | Moved to App Forge |
| Layers — planned | Canva-like composition with independently editable layers. | Planned App Forge tool (retained direction) |
| Models — planned | Work with 3D models. | Planned App Forge tool (retained direction) |
| Films — planned | Work with videos. | Planned App Forge tool (retained direction) |
| Waves — planned | Work with audio. | Planned App Forge tool (retained direction) |
| Photos — planned | Photoshop-like photo/JPEG editing. | Planned App Forge tool (retained direction) |
| Slides — planned | Create presentation slides. | Planned App Forge tool (retained direction) |

## Operate

| Product | Primary purpose | 2027 disposition |
|---|---|---|
| Resourcing | HR organization, role profiles, personnel and assignments, plus stage workflows, forms, communications and Careers recruiting. Add time tracking, approvals, personnel leave counters, announcements, signable documents, policies/manuals, a customizable public job board and an employee dashboard; [full scope](resourcing.md). | Main Rust rewrite |
| Procurement | Approved-vendor accreditation, offers, requisitions, purchase orders, RFQs and quotes. | Main Rust rewrite |
| Accounting | Money owed and actual cash flow: accounts, receivables, disbursements and transactions linked to obligations and settlement. | Main Rust rewrite |
| Approvals | Proposals reviewed by assigned approvers and reviewers, with durable review-round, decision and comment history. | Standalone development stopped; client maintenance continues |
| Sign | Digital document signing built around cryptographic provability. | Standalone development stopped |
| Content | Headless content management for pages, categories and associated files across multiple websites. | Main Rust rewrite |
| Pipelines (`operate-pipelines`) | A living, cross-app business process map: connect stages, teams, systems and decisions to the apps holding the work, follow live cards for deals, orders and tasks, redirect flows, and replay how work moved. | Premium after main apps |

## Commerce

| Product | Primary purpose | 2027 disposition |
|---|---|---|
| Products | Shared catalogue across suppliers and stores; profile workspaces, product content, categories, attributes, variants, collections, offers, bundles and eligibility. | Premium after main apps |
| Orders | Manual/API intake through fulfillment; independent shipment workflows with ownership, tasks, SLA, activity and configured logistics automations. | Premium after main apps |
| Inventory | Inventory records for clients and stock activity. | Premium after main apps |
| Payments | Order forms, invoice and payment links using configured payment options. | Premium after main apps |
| Fulfillments | 3PL accreditation, waybill printing, pickups and deliveries from approved vendors. | Premium after main apps |

## App platform

Develop and Cloud remain unassigned platform apps. The `app-forge` repository is a separately assigned Files-family product and is listed above; the repository prefix alone does not determine brand membership.

| App | Primary purpose | 2027 disposition |
|---|---|---|
| Develop (`app-develop`) | A local AI software team that plans, implements, tests, reviews and tries requested changes, escalating decisions, credentials and sign-off to the user while tracking projects and spending. | No new 2027 priority assigned |
| Cloud (`app-cloud`) | A layer-two manager over AWS, GCP and Azure that helps deploy projects and configure cloud support including CDN, logs, message sending, workers, queues, notifications and websockets. | No new 2027 priority assigned |

## Scope distinctions

- Inbox's Chat view is not the separate Chat app; Support also has Inbox, Chat and Board views.
- “HRIS”, “Ticket Tracker” and “Order Processing” appear in design examples for Resourcing, Support and Orders. Preserve those example labels when discussing the source, and use current names for product descriptions.
- Careers is part of the Resourcing description, not a separate app.
- PostgreSQL remains Tables' source of truth for data, permissions and constraints. The product notes do not impose this database on every app.
- Keep Procurement purchasing offers distinct from Products' catalogue and seller offers.
- UIUX concentrates on form and function; Designs concentrates on look and feel. These remain distinct tools inside the App Forge direction; their purposes do not become the Whiteboards or Diagrams descriptions.
- Pipelines maps work across back-office apps; its process nodes and live cards do not redefine an individual app's workflow board.
- Since the 2026-10-13 [Product Marks revision](../references/00396-officepress-product-marks-revision.md), the kit files Clients under `communicate/` and Content under `operate/`, matching this catalogue. The earlier `operate/clients` and `create/content` files are preserved history only.

- Standalone Approvals and Sign stop development; Resourcing still requires approvals and document signing. Pipelines stays in Operate while becoming premium. Deferred Inbox and premium Orders/Inventory remain active client deployments; roadmap state is not a shutdown instruction.

- App Forge uses Stackpress Rust; consult [App Forge architecture and framework boundary](app-forge.md), not the TypeScript proof scaffold, for its implementation direction.

## Complete descriptions

- [Files/Forge source, complete current request and marks](../references/00403-officepress-files-forge-revision.md) — load for current membership, the six planned tools, source KB snapshots and the precise Rust boundary.

- [Full descriptions of all 23 products](../references/00079-officepress-user-product-descriptions.md) — load when planning a feature, writing product copy or needing details beyond this catalogue; every supplied description is retained here.
- [Complete descriptions of the six added apps](../references/00394-officepress-new-app-descriptions.md) — load for the full user-supplied capability, workflow and file-format details, including the UIUX/Designs distinction and the App platform boundary.
- [Pipelines description and source wording](../references/00395-officepress-pipelines-description.md) — load when designing a cross-app process map, source-app links, live card movement, flow rewiring or historical replay.
- [Complete UI guideline family definitions](../references/00071-ui-guidelines-md-introduction.md) — load when checking family membership against the supplied written source.
