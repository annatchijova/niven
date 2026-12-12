# NIVEN demo

A static page (`index.html`, no build step) presenting five real, sealed
findings from NIVEN's engines against the real GRID dataset: Intelligence
(Leviatan's utility zone bias), Counterintelligence (Cloud9's own site
concession + detection horizon), the multiple-comparisons correction this
project caught in itself, a live narrator-fidelity catch, and Operator
buy discipline.

The page remains a curated static snapshot; it does not compute figures in
the browser and does not contain raw GRID data (which the license forbids
redistributing). To recalculate and verify its data-backed figures against
the local `niven.duckdb`, run from the repository root:

```bash
uv run python scripts/check_demo_figures.py
```

The read-only checker recomputes the seal, utility rates, site-concession
comparison, detection horizon, zone-repetition example, and Operator counts
from the engines. It exits nonzero if a displayed field differs from its expected value or a required
card or field marker is missing or duplicated. For comparison rows the check
includes the visible label and value together. Update the HTML by hand
after reviewing a mismatch. The narrator exhibit is a historical record of
specific model runs and is intentionally excluded from recalculation.

Open `index.html` directly in a browser, or deploy it as-is to any static
host (GitHub Pages, Vercel, Netlify) -- it has no backend and no build
step.
