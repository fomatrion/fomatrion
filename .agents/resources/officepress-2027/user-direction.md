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
