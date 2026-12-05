# Getting started: Tableau with Claude Code, the C-Tableau way

About 20 minutes of setup. After that, every Claude Code session starts with the design
rules, the recipes and the safety rails already loaded.

## 1. What you need

| Thing | Why | Get it |
|---|---|---|
| Claude Code | the assistant that reads this folder and works with you | claude.com/claude-code |
| Tableau Desktop or Tableau Public Desktop | where the vizzes get built | tableau.com |
| Git | to download this folder and pull updates | git-scm.com |
| Python 3.9 or newer (3.11 or newer for the `python -P` commands in the `tools/ctab_*` docs) | the scripts in `tableau-knowledge/tools/`, `narration-sync/` and `tools/` | python.org |
| `pip install duckdb` | only to build map tile packages with `tools/ctab_tiles.py` | pip |
| Node 18 or newer | only to convert a Tableau Next app with `tools/ctab_next.py` | nodejs.org (the LTS button) |
| Playwright and its Chromium: `pip install playwright`, then `python -m playwright install chromium` | only to capture a poster with `python tools/ctab.py vizpage poster <slug> --capture` | pip |
| A C-Tableau account and API key | only to host an extension or a viz page for Tableau Public | section 9 below |

## 2. Download this folder

Open a terminal and run:

```
git clone https://github.com/biochristy-byte/C-Tableau.git
```

Later, `git pull` inside the folder brings down everything new.

## 3. Give Claude its standing instructions

1. Pick the folder you will do Tableau work in (for example `Documents/Tableau`).
2. Copy `tableau-knowledge/CLAUDE.md.template` into it and rename the copy `CLAUDE.md`.
3. Open the copy and fix the `KNOWLEDGE =` line so it points to where you cloned C-Tableau.

Claude Code reads `CLAUDE.md` at the start of every session in that folder. That is what makes it
work the same way every time.

## 4. Install the slash commands and the skill

Copy these into your Claude folder (on Windows, `C:\Users\<you>\.claude\`), then restart Claude Code.

| Copy | To | Then type |
|---|---|---|
| `tableau-knowledge/claude-command/chart-brainstorm.md` | `.claude/commands/` | `/chart-brainstorm` |
| `tableau-knowledge/claude-command/tableau-scrubs.md` | `.claude/commands/` | `/tableau-scrubs` |
| the whole `narration-sync/` folder | `.claude/skills/` | `/narration-sync` |

### If you mostly use Claude Desktop (the chat app)

The chat app does not load this folder by itself, so give it the knowledge as one skill:

1. In the C-Tableau folder, run `python tableau-knowledge/tools/make_desktop_skill.py`.
   It writes `dist/tableau-craft.zip` and prints GREEN with the number of files packed.
2. In Claude Desktop: Customize > Skills, click +, then Create skill > Upload a skill, and pick that zip.
   If Skills is missing, turn on Code execution and file creation under Settings > Capabilities first.
3. Optional: make a Project called Tableau and paste the "Hard rules" and "How I like answers"
   sections of `tableau-knowledge/CLAUDE.md.template` into its instructions.
4. Ask anything Tableau, for example "brainstorm chart types for..." and the skill loads itself.

After every `git pull`, run step 1 again and re-upload so Desktop has the newest rules.

## 5. First sessions to try

Open Claude Code in your Tableau folder and paste one of these:

- `/chart-brainstorm Which hospital units lose the most nurses in year one? One row per nurse, 4,000 rows, readers are nurse managers.`
  You get four chart ideas, from the safe one to a showpiece, a recommendation, and the build card.
- `/tableau-scrubs Here is my CSV. Tell me what one row is, what is dirty, and what to fix before Tableau.`
- `Read tableau-knowledge/house-style.md and review this dashboard screenshot against every rule.`
- `I want to build a waffle chart with map layers. Walk me through it shelf by shelf.`
- `Check the contrast of white text on #4E79A7.` (Claude runs `tableau-knowledge/tools/a11y_check.py`.)
- `/narration-sync my-tip base.mp4 voice.m4a` to pair a silent screen recording with a voiceover.

## 6. The three rules that save you

1. **Never press Ctrl+S in Tableau Public.** There it publishes to the web. Use File > Save As.
   Claude's GUI scripts refuse that key. See `tableau-knowledge/never-ctrl-s-on-public.md`.
2. **Text contrast 7:1, no text under 10 pt.** Have Claude compute it. Screens and dark modes
   fool the eye.
3. **Grain first.** Before any chart, say what one row is. Most wrong numbers start there.

## 7. Ports for viz extensions

Each viz extension runs a small local server, and its `.trex` file points at that server's port. Two extensions on one port break each other. Never pick a port by hand. Tell Claude to run `python tools/port.py <extension-id>` first and use the number it prints (it saves it in `ports.json`, so commit that file). `python tools/port.py --check` finds clashes; `python tools/port.py --apply <extension-id> <folder>` moves a folder to its registered port.

## 8. Where everything is

| Folder | What is inside |
|---|---|
| `tableau-knowledge/` | design rules, recipes, XML traps, QA and data honesty. Start with its `README.md` |
| `tableau-knowledge/tools/` | tested scripts: build a `.twb`, check contrast, package a `.twbx`, refresh extracts |
| `narration-sync/` | the screen-recording-plus-voiceover skill |
| `tableau-garden-petals/` | the flower-chart viz extension. Double-click `Start-Petals.bat`, then read `START-HERE.txt` |
| `tableau-lollipop/` | the lollipop-chart viz extension. Double-click `Start-Lollipop.bat`, then read `START-HERE.txt` |
| `tableau-depth-lines/` | density contours drawn like a bathymetry map, from a scatter. Start with `Start-DepthLines.bat` and its `README.md` |
| `tableau-neurons/` | hierarchical edge bundling: nodes on a circle with links that bend through group hubs. Double-click `Start-Neurons.bat`, then read `START-HERE.txt` |
| `tableau-radar/` | a radar (spider) chart, one spoke per axis value and one outline per series. Double-click `Start-Radar.bat`, then read `START-HERE.txt` |
| `tableau-range-dot/` | shows where one member sits against a group, column by column, with range and middle-half bands. Start with `Start-RangeDot.bat` and its `README.md` |
| `tableau-reef/` | nested circle packing in a reef palette, with click-to-zoom. Double-click `Start-Reef.bat`, then read `START-HERE.txt` |
| `tableau-schools/` | clustered bubbles that swim into schools by category, with no overlaps. Double-click `Start-Schools.bat`, then read `START-HERE.txt` |
| `tableau-sketchbook/` | hand-drawn bar, line and dot charts. Start with `Start-Sketchbook.bat` and its `README.md` |
| `tableau-tide-lines/` | a ridgeline (joy plot) with an ocean-tide gradient. Double-click `Start-TideLines.bat`, then read `START-HERE.txt` |

## 9. Host an extension or a viz page on C-Tableau

C-Tableau hosts viz extensions and standalone viz pages at https://c-tableau.netlify.app, so a
Tableau Public workbook can show them. You need an account, and Claude needs an API key.

**Make an account (no password)**
1. Open https://c-tableau.netlify.app/account/ and type your email.
2. Type the sign-in code from the email. That creates the account and keeps you signed in on that browser.
3. Free accounts host 3 extensions and 3 live viz pages. C-Tableau Unlimited ($2 once) lifts both limits.

**Make an API key for Claude**
1. Signed in, open **API keys and links** (https://c-tableau.netlify.app/account/#/keys).
2. Under **Create a key**, give it a name (for example "Claude laptop"), pick how long it lasts
   (60 days by default), and press **Create key**.
3. Copy it right away. It starts with `ctab_` and is shown once only.
4. Save it in a file only you can read: `%USERPROFILE%\.secrets\ctab.env` on Windows,
   `~/.secrets/ctab.env` on a Mac. Put it on one line: `CTAB_API_KEY=ctab_...`.
   `tools/ctab.py` reads that file itself.
5. Check it works: `python tools/ctab.py me`. It prints your email and how many free extensions you have used, never the key.

Never paste the key into a chat, a room, a commit or a screenshot. If it leaks, press Revoke on the
same page and make a new one.

**Approval.** Every upload and every new version of an extension waits for the C-Tableau admin to
approve it, unless your account is trusted: then `ctab.py` says "Approved automatically (trusted
account)". `python tools/ctab.py status <id>` shows where it stands.

**Data apps built in Tableau Desktop.** No `.twbx` is needed. Desktop keeps each data app's source
in `Documents/My Tableau Repository/Packages/<id>/`, with a `.trex` that points at the app. Run
`python tools/ctab.py packages` to list them, newest first, each with its upload line. `ctab.py`
only reads that folder. The full route is in `tableau-knowledge/data-apps-on-tableau-public.md`,
"Where Tableau Desktop keeps a data app".

**The placeholder CSV for Tableau Public.** A Tableau Public workbook must have a data source, even
when everything it shows comes from a Web Page object. Connect
[`templates/placeholder.csv`](templates/placeholder.csv) (one column, one row). Then add a
fixed-size dashboard with a Web Page object set to your page address plus `?embed=1`, and save with
File > Save to Tableau Public As. Never press Ctrl+S. The full walk-through is in
`tableau-knowledge/extension-on-tableau-public.md` sections 5 and 6. A partner with a Claude
follows `tableau-knowledge/partner-viz-to-tableau-public.md` end to end.

## 10. Teach it back

When a session teaches you something (a trick, a trap, a rule from a talk), tell Claude:
"add this to the knowledge folder with where it came from." New house rules continue the numbering.
Commit it, and the next session, yours or anyone's, starts from there.
