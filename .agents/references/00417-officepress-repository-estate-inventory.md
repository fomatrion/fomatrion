# OfficePress repository estate inventory — 2026-12-01

Owner: [project estate and client continuity](../context/project-estate.md). Load
to find a current repository, compare its metadata with the roadmap, or avoid
confusing available repositories with active client deployments.

## Method and limits

Source: [OfficePress organization repositories](https://github.com/orgs/officepress/repositories),
queried through authenticated `gh api --paginate --slurp` at
`orgs/officepress/repos?per_page=100&type=all`. All returned pages were consumed.
The [selected API metadata snapshot](../resources/officepress-2027/repository-metadata.json)
retains exact names, descriptions, URLs, visibility, branch, language, flags,
push dates and administrative update timestamps. No credentials or permission
objects are archived. The [source manifest](../resources/officepress-2027/source-manifest.json)
binds its hash. Metadata is a dated discovery receipt, not source-code QA.

All **30** returned repositories use default branch `main`; none is archived,
disabled or a fork. **29 are private**; `officepress/officepress` alone is public.
Languages below are GitHub primary-language metadata, not a dependency audit.
`pushed_at` is the exact UTC last-push timestamp, not deployment or usage evidence.
Descriptions are copied as repository metadata, including stale/misleading labels.

## Complete returned repository list

| Repository | GitHub description | Primary language | Last push (UTC) | 2027 disposition |
|---|---|---|---|---|
| [app-cloud](https://github.com/officepress/app-cloud) | Self hosted serverless deployer | HTML | `2026-08-24T11:12:41Z` | No new 2027 priority assigned; repository discovered |
| [app-develop](https://github.com/officepress/app-develop) | AI Development Team Management | TypeScript | `2026-10-20T02:53:20Z` | No new 2027 priority assigned; repository discovered |
| [app-factory](https://github.com/officepress/app-factory) | End to End development software | TypeScript | `2026-11-25T05:26:12Z` | No new 2027 priority assigned; repository discovered |
| [app-forge](https://github.com/officepress/app-forge) | A desktop container for productivity software | Rust | `2026-11-26T05:23:10Z` | Separate creative-tool project |
| [commerce-inventory](https://github.com/officepress/commerce-inventory) | Inventory Management System | HTML | `2026-11-26T06:59:59Z` | Premium after main; active client site |
| [commerce-orders](https://github.com/officepress/commerce-orders) | Order Processing System | TypeScript | `2026-11-25T08:44:13Z` | Premium after main; active client site |
| [commerce-payments](https://github.com/officepress/commerce-payments) | Cart and Checkout | (not reported) | `2026-08-21T11:46:25Z` | Premium after main |
| [commerce-products](https://github.com/officepress/commerce-products) | Product Information Management | HTML | `2026-11-12T08:06:17Z` | Premium after main |
| [communicate-clients](https://github.com/officepress/communicate-clients) | Customer Relation Management | (not reported) | `2026-08-21T11:45:44Z` | Main |
| [communicate-inbox](https://github.com/officepress/communicate-inbox) | Webmail Client | JavaScript | `2026-10-06T18:32:29Z` | Deferred new development; active client site |
| [communicate-support](https://github.com/officepress/communicate-support) | Support Ticket Tracker | TypeScript | `2026-11-26T18:09:23Z` | Main; active client site; continue TS maintenance |
| [create-context](https://github.com/officepress/create-context) | For forming product ideas, business formation, acts as knowledge or references for further development | TypeScript | `2026-11-12T08:29:09Z` | Deferred until Drive; revisit after other apps |
| [create-designs](https://github.com/officepress/create-designs) | Agent design system | TypeScript | `2026-11-14T10:54:17Z` | Creative work moved to App Forge |
| [create-drive](https://github.com/officepress/create-drive) | local hosted files or connect to a CDN | JavaScript | `2026-10-13T13:47:22Z` | Deferred; revisit after other apps |
| [create-forms](https://github.com/officepress/create-forms) | Form Builder and Response Gathering | TypeScript | `2026-09-15T14:15:50Z` | Deferred until Drive; revisit after other apps |
| [create-graphics](https://github.com/officepress/create-graphics) | Portable Network Graphic Editor | TypeScript | `2026-11-14T10:53:58Z` | Creative work moved to App Forge |
| [create-tables](https://github.com/officepress/create-tables) | Spreadsheets to PGSQL GUI | TypeScript | `2026-08-28T02:43:41Z` | Deferred until Drive; revisit after other apps |
| [create-uiux](https://github.com/officepress/create-uiux) | For wireframes, web/mobile/desktop apps designs | TypeScript | `2026-10-22T07:07:20Z` | Creative work moved to App Forge |
| [officepress](https://github.com/officepress/officepress) | Organization Description | TypeScript | `2026-11-16T11:39:30Z` | Central knowledge, brand assets, website and TypeScript proofs |
| [officepress-os](https://github.com/officepress/officepress-os) | Office Operating System | TypeScript | `2026-12-01T06:51:48Z` | 2027 Rust server app host |
| [operate-accounting](https://github.com/officepress/operate-accounting) | Accounting Operations Tool | JavaScript | `2026-09-10T01:00:20Z` | Main |
| [operate-approvals](https://github.com/officepress/operate-approvals) | Approval Workflow Platform | TypeScript | `2026-10-16T04:06:15Z` | Standalone development stopped; active client site |
| [operate-content](https://github.com/officepress/operate-content) | Content Management System | (not reported) | `2026-10-05T13:51:52Z` | Main |
| [operate-marketing](https://github.com/officepress/operate-marketing) | Digital Marketing Analytics | (not reported) | `2026-08-21T11:45:59Z` | No new 2027 priority assigned; repository discovered |
| [operate-pipelines](https://github.com/officepress/operate-pipelines) | Turns business process into one living map — every process, every handoff, every customer, every payment, moving in real time, with you directing the traffic. | JavaScript | `2026-10-13T13:45:05Z` | Premium after main; stays Operate |
| [operate-procurement](https://github.com/officepress/operate-procurement) | Procurement Operations System | HTML | `2026-10-13T13:45:15Z` | Main |
| [operate-resourcing](https://github.com/officepress/operate-resourcing) | Human Resource Management | HTML | `2026-10-30T04:03:13Z` | Main; active client site; continue TS maintenance |
| [operate-shorts](https://github.com/officepress/operate-shorts) | URL Shortener Links | (not reported) | `2026-08-21T11:45:27Z` | No new 2027 priority assigned; repository discovered |
| [operate-sign](https://github.com/officepress/operate-sign) | URL Shortener Links | JavaScript | `2026-10-07T18:14:08Z` | Standalone development stopped |
| [viber-platform](https://github.com/officepress/viber-platform) | (no description) | Python | `2026-09-29T05:25:38Z` | No new 2027 priority assigned; repository discovered |

## Coverage and reconciliation

- The user-confirmed [six active client sites](../context/project-estate.md#active-client-sites)
  are the deployment authority. Matching repository names do not identify the
  deployed revision; no client HTTP/authentication or production data was probed.
- No dedicated `commerce-fulfillments` repository appears in the returned set.
  Fulfillments remains a user-selected premium product, not a fabricated repo.
- No dedicated Chat, Meet, Calendar, Agent, Whiteboards or Diagrams repository
  appears in this set. This does not cancel their product descriptions or imply
  that an app cannot exist within another project. Forge owns creative tools.
- `app-factory`, `operate-marketing`, `operate-shorts` and `viber-platform` are
  discovered projects, not additions to the 2027 implementation priority list.
  Develop and Cloud retain prior descriptions without a newly selected priority.
- `operate-sign` currently describes itself as “URL Shortener Links”; preserve
  that as API metadata, not as a correction to Sign’s accepted signing purpose.
- Historical references to `operations-resourcing`, `operations-support` and
  `office-inbox` remain dated provenance. Route current work through the names
  in this inventory; no repository rename or redirect was independently proved.
- Premium, deferred and stopped-new-development states coexist with continued
  maintenance of client-used TypeScript repositories. No repository/archive,
  branch, code, deployment or data changes were made by the scan.
