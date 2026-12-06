# C-Tableau

Everything Chris and Claude learned building Tableau dashboards and viz extensions,
plus ten working viz extensions you can run (listed below). Free, MIT licensed.

## Get updates

- New extensions and fixes ship often. On GitHub, click **Watch** (top right), then **Custom**, then check
  **Releases**. You get an email for each new release without the noise of every commit. Choose **All Activity**
  instead if you want every change.
- Downloaded an extension's `.trex` from c-tableau.netlify.app? Your workbook loads it from that site, so most fixes
  reach you on their own. You only need a new `.trex` when a release note says so.
- Running an extension from this folder with its `Start-*.bat`? That `.trex` loads from your own computer
  (localhost), so fixes arrive only when you run `git pull` and restart the Start window.
- Star the repo to find it again later.

| I want to | Go to |
| --- | --- |
| Set up Claude for Tableau in 20 minutes | [`GETTING-STARTED.md`](GETTING-STARTED.md): standing instructions, slash commands, the Claude Desktop skill, first prompts |
| Brainstorm chart types with Claude | [`/chart-brainstorm`](tableau-knowledge/claude-command/chart-brainstorm.md): four options from safe to showpiece, each with its build recipe |
| Have Claude design or build Tableau work well | [`tableau-knowledge/`](tableau-knowledge/README.md). Point your Claude at it and say "read tableau-knowledge/README.md, then help me build a dashboard." |
| Rebuild the flower garden dashboard (MM 2026 week 44, PISA and AI) | [`tableau-garden-petals/example-pisa/`](tableau-garden-petals/example-pisa/README.md): data script, exact dark settings, shelf-by-shelf steps (design inspired by *In Full Bloom* by Külli Esko) |
| Use or copy a viz extension | Pick one from the list under this table |
| Put a partner's app or viz on Tableau Public (hosting playbook) | [`partner-viz-to-tableau-public.md`](tableau-knowledge/partner-viz-to-tableau-public.md) (the whole path, in order), [`data-apps-on-tableau-public.md`](tableau-knowledge/data-apps-on-tableau-public.md) (data apps) and [`extension-on-tableau-public.md`](tableau-knowledge/extension-on-tableau-public.md) (viz extensions) |
| Build map tiles for a big dataset | [`tools/ctab_tiles.py`](tools/ctab_tiles.py): builds and checks a pre-counted tile package so a viz page can draw millions of points. Needs `pip install duckdb` |
| Convert a Tableau Next data app | [`tools/ctab_next.py`](tools/ctab_next.py): turns the app's source into a plain static web app for a C-Tableau viz page. Needs Node 18 or newer |
| Show your own viz extension on Tableau Public (hosted page in a Web Page object) | [`tableau-knowledge/extension-on-tableau-public.md`](tableau-knowledge/extension-on-tableau-public.md): build, test, host, thumbnail, dashboard steps, publish |
| Put a Tableau data app (`scaffold-data-app`, `queryAsync`) on Tableau Public | [`tableau-knowledge/data-apps-on-tableau-public.md`](tableau-knowledge/data-apps-on-tableau-public.md): upload the `.twbx`, or upload straight from the `Packages/<id>` folder Tableau Desktop keeps in `Documents/My Tableau Repository` (`python tools/ctab.py packages` finds it), give the viz page a CSV per data source, type the data source name. The app runs unchanged. Built on Sample Superstore? Skip the CSV: `vizpage publish --shared-data superstore` uses C-Tableau's shared copy |
| Host a viz extension online | **c-tableau.netlify.app**: 3 extensions free, then C-Tableau Unlimited for $2 once (unlimited hosting plus every public community extension) |
| Submit an extension to the Tableau Exchange | [`tableau-garden-petals/exchange/`](tableau-garden-petals/exchange/SUBMISSION.md): manifest, icon, screenshots, privacy policy, terms and the contributor email |
| Share a Claude skill on the C-Tableau skills shelf | [`tableau-knowledge/sharing-skills-on-c-tableau.md`](tableau-knowledge/sharing-skills-on-c-tableau.md): what the upload page accepts, the packed-`.skill`-in-a-zip trap, a checklist for your Claude |
| Pair a silent screen recording with a voiceover | [`narration-sync/`](narration-sync/SKILL.md), a Claude skill |
| Add a settings gear to a Tableau extension (in-viz chart-type picker, or a dashboard parameter and filter gear with search, presets and reset) | [`skills/tableau-settings-gear/`](skills/tableau-settings-gear/SKILL.md), a Claude skill |
| Use the tested scripts (build a `.twb`, check contrast, package a `.twbx`) | [`tableau-knowledge/tools/`](tableau-knowledge/tools/README.md) |
| Stop a Tableau Public workbook from being published by accident | [`tableau-knowledge/never-ctrl-s-on-public.md`](tableau-knowledge/never-ctrl-s-on-public.md) |

## The viz extensions

| Folder | What it draws |
| --- | --- |
| [`tableau-depth-lines/`](tableau-depth-lines/README.md) | Density contours from a scatter, drawn like a bathymetry map |
| [`tableau-garden-petals/`](tableau-garden-petals/README.md) | One flower per row, one petal per category, in three views |
| [`tableau-lollipop/`](tableau-lollipop/README.md) | A lollipop chart with 84 settings |
| [`tableau-neurons/`](tableau-neurons/README.md) | Hierarchical edge bundling: nodes on a circle, links bent through group hubs |
| [`tableau-radar/`](tableau-radar/README.md) | A radar (spider) chart with a floating settings panel |
| [`tableau-range-dot/`](tableau-range-dot/README.md) | Where one member sits against a group, column by column |
| [`tableau-reef/`](tableau-reef/README.md) | Nested circle packing in a reef palette, with click-to-zoom |
| [`tableau-schools/`](tableau-schools/README.md) | Clustered bubbles that settle into schools by category |
| [`tableau-sketchbook/`](tableau-sketchbook/README.md) | Hand-drawn bar, line and dot charts |
| [`tableau-tide-lines/`](tableau-tide-lines/README.md) | A ridgeline (joy plot) with an ocean-tide gradient |

`tableau-knowledge/` is the knowledge folder, not an extension.

Not included: Tableau's own Extensions API library (each extension's `lib/README.md` says how to
get it) and the Makeover Monday data (the PISA recipe says how to reshape it).

One thing to know before you publish: Tableau Public only runs Tableau-approved extensions, so a
workbook that uses your own self-hosted extension shows visitors "isn't currently supported". Tested
11/05/2026: it loads and renders in Tableau Public Desktop 2026.1 (Add Extension > Access Local Viz
Extensions) while you author, and Public Desktop refuses a manifest whose `author` has no `email`
attribute, so ship `email=""`. Details: [`viz-extensions.md`](tableau-knowledge/viz-extensions.md).
To show an extension on Tableau Public anyway, run it as a hosted web page inside a dashboard Web
Page object: [`extension-on-tableau-public.md`](tableau-knowledge/extension-on-tableau-public.md).
