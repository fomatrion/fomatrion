# App Forge investor briefing

The final deliverable is `app-forge-product-investment-briefing.docx`.

Scope: App Forge only, at prototype and preseed stage, with a prospective CEO responsible for operationalizing the business. The 16 page briefing includes seven visuals, primary source research, proposed commercial strategy, and explicitly labeled market and financial scenarios. It does not establish an App Forge valuation or fundraising ask.

## Workspace

- `build_briefing.py` is the editable document source.
- `make_figures.mjs` creates five original SVG and PNG explanatory figures.
- `assets/` contains those figures and two unchanged archived prototype screenshots.
- `research/sources.json` records source URLs, dates, project paths and supported claims.
- `qa/` contains render images, the internal PDF, and verification notes. These are review intermediates, not additional deliverables.

Research was checked on 13 November 2026. Prices and financing context should be refreshed before later circulation. All modeled prices, filters, conversion rates, churn, CAC, burn, and funding caps are planning assumptions.

## Rebuild

Use the managed Codex artifact runtime rather than system runtimes or repository installs. Supply its Node package directory via `ARTIFACT_NODE_MODULES`, then run `make_figures.mjs` with the managed Node executable and `build_briefing.py` with managed Python. The Python dependency is `python-docx`; figure rasterization uses `sharp`.

Render using the Documents skill `render_docx.py` with the bundled LibreOffice and Poppler on PATH. Reinspect every page after changes. The final document has no tracked revisions, external image dependencies, or macro content.
