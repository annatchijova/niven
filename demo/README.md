# NIVEN demo

A static page (`index.html`, no build step) presenting five real, sealed
findings from NIVEN's engines against the real GRID dataset: Intelligence
(Leviatan's utility zone bias), Counterintelligence (Cloud9's own site
concession + detection horizon), the multiple-comparisons correction this
project caught in itself, a live narrator-fidelity catch, and Operator
buy discipline.

Every number on the page is a frozen snapshot from one real run of the
engines (`src/niven/engine/`) against the licensed GRID data, taken in
this project's own session — not computed live by this page, and not raw
GRID data (which the license forbids redistributing). To regenerate the
numbers against a fresh build of `niven.duckdb`, re-run the relevant
`niven.engine.*` calls and update the static figures by hand; there is no
script for this yet because the page is a curated set of five cases, not
a generic report.

Open `index.html` directly in a browser, or deploy it as-is to any static
host (GitHub Pages, Vercel, Netlify) -- it has no backend and no build
step.
