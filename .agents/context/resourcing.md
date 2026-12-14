# Resourcing product direction

Authority: the accepted Resourcing description plus the user's **2026-12-01**
[2027 direction](product-direction-2027.md). These are product requirements;
existing deployment does not establish that the additions are implemented.

## Existing scope retained

Resourcing manages organization structure, role profiles, personnel and work
assignments. HR coordinates stage-based workflows, collects information through
forms, prepares messages and documents, and manages job posts and applicants
through Careers. Careers is part of Resourcing, not a separate app.
The [original complete product descriptions](../references/00079-officepress-user-product-descriptions.md)
retain this baseline; load them when comparing an existing feature or port.

## Required additions

| Area | Accepted requirement |
|---|---|
| Time tracking | Track personnel time, including employee punch in / punch out. |
| Approvals | Include approvals in Resourcing and its employee dashboard. |
| Leaves | Manage leaves with a counter per personnel; expose leaves in the employee dashboard. |
| Announcements | Manage announcements and show them to employees. |
| User / employee documents | Manage employee documents, including signing capabilities. |
| Policy management | Manage SOPs and operating manuals; expose policies/manuals pertaining to the employee's role. |
| Public job board | Admins can customize the public job board by uploading logos and CSS. Guests can apply. |
| Benefits reference | Employees can look up benefits and reference identifiers, such as health card ID and SSS ID, and other information they need as reference. |

## Employee dashboard

The dashboard includes all of the following:

- Time tracking with punch in / punch out.
- Approvals.
- Leaves, backed by personnel-specific counters.
- Announcements.
- Benefits and reference information, including health card ID and SSS ID.
- Employee documents, with the requested document-signing capability.
- Policies and manuals pertaining to the employee's role.

The dashboard, public guest application flow and admin customization are
distinct audiences and responsibilities. Guest access to apply does not imply
access to employee documents, benefits identifiers or HR administration.

## Product and transition boundaries

Resourcing is one of the six main OfficePress OS apps to rewrite in Stackpress
Rust. Continue maintenance of the existing client-used TypeScript application;
the [active site record](project-estate.md#active-client-sites) records the
user-confirmed deployment without claiming the new features are live.

Approvals and Sign stop standalone development, while approvals and document
signing remain required inside Resourcing. No signature provider, legal
assurance, leave accrual/carry-over formula, time/payroll calculation, approval
routing, benefits integration or policy acknowledgement/versioning behavior was
specified. Do not invent those contracts or treat reference IDs as a request
for a government/health-provider integration. The public job board's CSS upload
behavior and guest-application data flow still need implementation design.

See the [complete 2027 request and follow-ups](../references/00415-officepress-2027-direction-source.md)
when resolving details; no unselected subfeature blocks recording this direction.
