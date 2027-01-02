# Commands Report — Changelog History

## Status Legend

| Status | Meaning |
|--------|---------|
| ✅ `COMPLETE (reason)` | Action was taken and resolved successfully |
| ❌ `INVALID (reason)` | Finding was incorrect, not applicable, or intentional |
| ✋ `ON HOLD (reason)` | Action deferred — waiting on external dependency or user decision |

---

## [2026-03-13 04:23 PM PKT] Claude Code v2.1.74

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `name` to frontmatter table — display name for the skill | ❌ INVALID (skill-only field, not applicable to commands frontmatter) |
| 2 | HIGH | New Field | Add `disable-model-invocation` to frontmatter table — prevents auto-loading | ❌ INVALID (skill-only field, not applicable to commands frontmatter) |
| 3 | HIGH | New Field | Add `user-invocable` to frontmatter table — hides from `/` menu | ❌ INVALID (skill-only field, not applicable to commands frontmatter) |
| 4 | HIGH | New Field | Add `context` to frontmatter table — fork to run in subagent context | ❌ INVALID (skill-only field, not applicable to commands frontmatter) |
| 5 | HIGH | New Field | Add `agent` to frontmatter table — subagent type for context: fork | ❌ INVALID (skill-only field, not applicable to commands frontmatter) |
| 6 | HIGH | New Field | Add `hooks` to frontmatter table — lifecycle hooks scoped to skill | ❌ INVALID (skill-only field, not applicable to commands frontmatter) |
| 7 | HIGH | New Command | Add `/btw <question>` — ask a quick side question without adding to conversation | ✅ COMPLETE (added as #53 in Session tag) |
| 8 | HIGH | New Command | Add `/hooks` — manage hook configurations for tool events | ✅ COMPLETE (added as #30 in Extensions tag) |
| 9 | HIGH | New Command | Add `/insights` — generate session analysis report | ✅ COMPLETE (added as #17 in Context tag) |
| 10 | HIGH | New Command | Add `/plugin` — manage Claude Code plugins | ✅ COMPLETE (added as #33 in Extensions tag) |
| 11 | HIGH | New Command | Add `/skills` — list available skills | ✅ COMPLETE (added as #35 in Extensions tag) |
| 12 | HIGH | New Command | Add `/upgrade` — open upgrade page to switch plan tier | ✅ COMPLETE (added as #3 in Auth tag) |
| 13 | HIGH | Removed Command | Remove `/output-style` — deprecated in v2.1.73, use `/config` instead | ✅ COMPLETE (removed from Config tag) |
| 14 | HIGH | Removed Command | Remove `/bug` row — now listed as alias under `/feedback` | ✅ COMPLETE (removed row, added "Alias: /bug" to /feedback description) |
| 15 | HIGH | Changed Description | Update `/passes` — repurposed from review passes to referral sharing | ✅ COMPLETE (updated description, kept in Model tag) |
| 16 | HIGH | Changed Description | Update `/review` — deprecated, replaced by `code-review` marketplace plugin | ✅ COMPLETE (updated description in Project tag) |
| 17 | MED | Changed Description | Update `/stickers` — changed from UI sticker packs to ordering physical stickers | ✅ COMPLETE (updated description in Config tag) |

---

## [2026-03-15 12:50 PM PKT] Claude Code v2.1.76

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/color [color\|default]` to Config tag — set prompt bar color for current session | ✅ COMPLETE (added as #4 in Config tag) |
| 2 | HIGH | New Command | Add `/effort [low\|medium\|high\|max\|auto]` to Model tag — set model effort level | ✅ COMPLETE (added as #38 in Model tag) |
| 3 | MED | Changed Description | Update `/status` — now "Open the Settings interface (Status tab)" instead of "Show a concise session status summary" | ✅ COMPLETE (updated description at #20 in Context tag) |
| 4 | MED | Changed Description | Update `/desktop` — now "Continue the current session in the Claude Code Desktop app. macOS and Windows only." | ✅ COMPLETE (updated description at #49 in Remote tag) |
| 5 | LOW | Changed Argument | Update `/init` — official docs dropped `[prompt]` argument hint | ✅ COMPLETE (removed [prompt] hint at #45 in Project tag) |

---

## [2026-03-17 12:45 PM PKT] Claude Code v2.1.77

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Alias | Add `Alias: /branch` to `/fork` entry (v2.1.77 renamed fork→branch) | ✅ COMPLETE (added "Alias: /branch" to /fork at #59 in Session tag) |
| 2 | HIGH | New Aliases | Add aliases to 8 commands: `/clear` (+/reset, /new), `/config` (+/settings), `/desktop` (+/app), `/exit` (+/quit), `/rewind` (+/checkpoint), `/resume` (+/continue), `/remote-control` (+/rc), `/mobile` (+/ios, /android) | ✅ COMPLETE (added alias notations to all 8 command descriptions) |
| 3 | MED | Changed Description | Update `/diff` — "Open an interactive diff viewer showing uncommitted changes and per-turn diffs" | ✅ COMPLETE (updated description at #44 in Project tag) |
| 4 | MED | Changed Description | Update `/memory` — "Edit CLAUDE.md memory files, enable or disable auto-memory, and view auto-memory entries" | ✅ COMPLETE (updated description at #37 in Memory tag) |
| 5 | MED | Changed Description | Update `/copy` — "Copy the last assistant response to clipboard. Shows interactive picker for code blocks" | ✅ COMPLETE (updated description at #27 in Export tag) |
| 6 | MED | Changed Description | Update `/mobile` — "Show QR code to download the Claude mobile app" | ✅ COMPLETE (updated description + aliases at #52 in Remote tag) |
| 7 | MED | Changed Description | Update `/remote-control` — "Make this session available for remote control from claude.ai" | ✅ COMPLETE (updated description + alias at #53 in Remote tag) |
| 8 | LOW | Frontmatter Scope | 6 skill-only fields still absent from report (intentional scoping) | ❌ INVALID (skill-only fields — same determination as v2.1.74 run) |

---

## [2026-03-18 11:38 PM PKT] Claude Code v2.1.78

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/voice` to Config tag — toggle push-to-talk voice dictation | ✅ COMPLETE (added as #15 in Config tag) |
| 2 | HIGH | Inverted Alias | Swap `/fork` → `/branch` as primary, `/fork` as alias | ✅ COMPLETE (swapped to `/branch` at #56 in Session tag, re-sorted alphabetically) |
| 3 | MED | New Alias | Add `/allowed-tools` alias to `/permissions` | ✅ COMPLETE (added alias to #7 in Config tag) |
| 4 | MED | New Argument | Add `[N]` argument syntax to `/copy` | ✅ COMPLETE (updated to `/copy [N]` at #28 in Export tag) |
| 5 | LOW | Frontmatter Scope | 6 skill-only fields absent from report (intentional scoping) | ❌ INVALID (skill-only fields — same determination as v2.1.74 and v2.1.77 runs) |

---

## [2026-03-19 11:54 AM PKT] Claude Code v2.1.79

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Frontmatter Scope | 6 skill-only fields absent from report (intentional scoping) | ❌ INVALID (skill-only fields — same determination as v2.1.74, v2.1.77, and v2.1.78 runs) |

---

## [2026-03-20 08:33 AM PKT] Claude Code v2.1.80

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | New Field | Add `effort` to frontmatter table — override model effort level when command is invoked (v2.1.80) | ✅ COMPLETE (added as 5th field, then repositioned to 8th when full field set was added) |
| 2 | HIGH | QA Correction | Add 6 missing fields (`name`, `disable-model-invocation`, `user-invocable`, `context`, `agent`, `hooks`) — official docs state commands support "the same frontmatter" as skills; previous INVALID determinations (v2.1.74–v2.1.79) were incorrect | ✅ COMPLETE (added all 6 fields, count updated 5 → 11, field order matches official docs) |
| 3 | HIGH | Cross-Report Fix | Add `effort` to skills report (`claude-skills.md`) — field was missing there too | ✅ COMPLETE (added as 8th field in skills report, count updated 10 → 11) |

---

## [2026-03-21 09:08 PM PKT] Claude Code v2.1.81

No priority action items — report is fully in sync with official documentation (11 frontmatter fields, 63 built-in commands).

---

## [2026-03-23 09:48 PM PKT] Claude Code v2.1.81

No priority action items — report is fully in sync with official documentation (11 frontmatter fields, 63 built-in commands).

---

## [2026-03-25 08:07 PM PKT] Claude Code v2.1.83

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/schedule [description]` to Remote tag — Create, update, list, or run Cloud scheduled tasks | ✅ COMPLETE (added as #56 in Remote tag, count updated 63 → 64) |

---

## [2026-03-26 01:01 PM PKT] Claude Code v2.1.84

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `shell` to frontmatter table — shell for `!command` blocks (`bash` or `powershell`) | ✅ COMPLETE (added as 12th field before `hooks`, count updated 11 → 12) |
| 2 | LOW | Changed Argument | Add `[on\|off]` argument hint to `/fast` command | ✅ COMPLETE (updated `/fast` to `/fast [on\|off]` at #40 in Model tag) |

---

## [2026-03-27 06:25 PM PKT] Claude Code v2.1.85

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `paths` to frontmatter table — glob patterns that limit when a skill is activated | ✅ COMPLETE (added as 6th field after `user-invocable`, count updated 12 → 13) |

---

## [2026-03-28 06:05 PM PKT] Claude Code v2.1.86

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Argument | Update `/add-dir` — add `<path>` required argument hint per official docs | ✅ COMPLETE (updated at #44 in Project tag) |
| 2 | MED | Changed Argument | Update `/branch` — add `[name]` optional argument hint per official docs | ✅ COMPLETE (updated at #57 in Session tag) |
| 3 | MED | Changed Argument | Update `/model` — add `[model]` optional argument hint per official docs | ✅ COMPLETE (updated at #41 in Model tag) |
| 4 | MED | Changed Argument | Update `/plan` — add `[description]` optional argument hint per official docs | ✅ COMPLETE (updated at #43 in Model tag) |
| 5 | MED | Changed Argument | Update `/pr-comments` — add `[PR]` optional argument hint per official docs | ✅ COMPLETE (updated at #47 in Project tag) |
| 6 | MED | Changed Argument | Update `/passes` — remove `[number]` argument hint (not in official docs) | ✅ COMPLETE (updated at #42 in Model tag) |
| 7 | MED | Changed Argument | Update `/rename` — change from `<name>` (required) to `[name]` (optional) per official docs | ✅ COMPLETE (updated at #62 in Session tag) |
| 8 | LOW | Changed Argument | Update `/compact` — change argument label from `[prompt]` to `[instructions]` per official docs | ✅ COMPLETE (updated at #60 in Session tag) |
| 9 | LOW | Changed Argument | Update `/feedback` — change argument label from `[description]` to `[report]` per official docs | ✅ COMPLETE (updated at #24 in Debug tag) |

---

## [2026-03-31 06:55 PM PKT] Claude Code v2.1.88

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Description Sync | Synced all 43 command descriptions to match official docs — behavioral clarifications (`/vim` toggle, `/sandbox` toggle, `/hooks` view), expanded detail (`/effort` persistence, `/copy` SSH write, `/model` effort arrows), and wording alignment across Auth, Config, Context, Debug, Export, Extensions, Model, Project, Remote, and Session tags | ✅ COMPLETE (all 64 descriptions now match official docs at code.claude.com/docs/en/commands) |

---

## [2026-04-01 12:26 PM PKT] Claude Code v2.1.89

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/init` — official docs now use `CLAUDE_CODE_NEW_INIT=1` instead of `=true` | ✅ COMPLETE (updated env var value from `=true` to `=1` to match official docs) |

---

## [2026-04-02 09:14 PM PKT] Claude Code v2.1.90

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/permissions` — official docs expanded to describe interactive dialog with scope rules, directory management, and auto mode denial review | ✅ COMPLETE (updated description to match official docs) |
| 2 | MED | New Alias | Add `/bashes` alias to `/tasks` command per official docs | ✅ COMPLETE (added "Alias: /bashes" to /tasks at #27 in Debug tag) |

---

## [2026-04-03 08:34 PM PKT] Claude Code v2.1.91

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/powerup` to Config tag — Discover Claude Code features through quick interactive lessons with animated demos | ✅ COMPLETE (added as #26 in Debug tag — resolved in v2.1.92 run) |

---

## [2026-04-04 10:40 PM PKT] Claude Code v2.1.92

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/powerup` to Debug tag — Discover Claude Code features through quick interactive lessons with animated demos | ✅ COMPLETE (added as #26 in Debug tag, recurring from v2.1.91) |
| 2 | HIGH | New Command | Add `/setup-bedrock` to Auth tag — Configure Amazon Bedrock authentication, region, and model pins through an interactive wizard | ✅ COMPLETE (added as #3 in Auth tag) |
| 3 | HIGH | New Command | Add `/ultraplan <prompt>` to Model tag — Draft a plan in an ultraplan session, review it in your browser, then execute remotely or send it back | ✅ COMPLETE (added as #45 in Model tag) |
| 4 | HIGH | Removed Command | Remove `/vim` from Config tag — removed in v2.1.92 (max-version: 2.1.91), use `/config` Editor mode instead | ✅ COMPLETE (removed from Config tag) |
| 5 | HIGH | Removed Command | Remove `/pr-comments [PR]` from Project tag — removed in v2.1.91 (max-version: 2.1.90), ask Claude directly | ✅ COMPLETE (removed from Project tag) |
| 6 | MED | Changed Description | Update `/release-notes` — now "View the changelog in an interactive version picker. Select a specific version to see its release notes, or choose to show all versions." | ✅ COMPLETE (updated description at #27 in Debug tag) |

---

## [2026-04-08 09:35 PM PKT] Claude Code v2.1.96

No priority action items — report is fully in sync with official documentation (13 frontmatter fields, 65 built-in commands).

---

## [2026-04-09 11:31 PM PKT] Claude Code v2.1.97

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/autofix-pr [prompt]` to Remote tag — Spawn a web session that watches the current branch's PR and pushes fixes when CI fails or reviewers leave comments | ✅ COMPLETE (added as #51 in Remote tag, count updated 65 → 68) |
| 2 | HIGH | New Command | Add `/teleport` to Remote tag — Pull a Claude Code on the web session into this terminal. Alias: `/tp` | ✅ COMPLETE (added as #59 in Remote tag) |
| 3 | HIGH | New Command | Add `/web-setup` to Remote tag — Connect GitHub account to Claude Code on the web using local `gh` CLI credentials | ✅ COMPLETE (added as #60 in Remote tag) |
| 4 | MED | Changed Description | Update `/add-dir` — official docs now include caveat about `.claude/` config not being discovered from added directory | ✅ COMPLETE (updated description at #46 in Project tag) |

---

## [2026-04-13 08:00 PM PKT] Claude Code v2.1.101

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/setup-vertex` to Auth tag — Configure Google Vertex AI authentication, project, region, and model pins through an interactive wizard. Only visible when `CLAUDE_CODE_USE_VERTEX=1` is set | ✅ COMPLETE (added as #4 in Auth tag, count updated 68 → 69) |

---

## [2026-04-14 11:13 PM PKT] Claude Code v2.1.107

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `when_to_use` to frontmatter table — additional context for when Claude should invoke the skill, appended to `description` in the listing (count 13 → 14) | ✅ COMPLETE (added after `description` field, count updated 13 → 14) |
| 2 | HIGH | New Command | Add `/team-onboarding` to Project tag — Generate a team onboarding guide from Claude Code usage history (count 69 → 70) | ✅ COMPLETE (added as #52 in Project tag, count updated 69 → 70) |
| 3 | MED | Scope Decision | 5 bundled skills (`/batch`, `/claude-api`, `/debug`, `/loop`, `/simplify`) listed in official docs unified table but excluded per report's current scoping disclaimer | ❌ INVALID (user chose to keep report scoped to built-in commands only — disclaimer retained) |
| 4 | MED | Changed Description | Update `/doctor` — add "Press `f` to have Claude fix any reported issues" | ✅ COMPLETE (added status icons and `f` key fix detail to description) |
| 5 | MED | Changed Description | Update `/schedule` — terminology changed from "Cloud scheduled tasks" to "routines" | ✅ COMPLETE (updated terminology in description) |

---

## [2026-04-16 08:20 PM PKT] Claude Code v2.1.110

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | New Alias | Add `/undo` alias to `/rewind` entry — added in v2.1.108 | ✅ COMPLETE (added `/undo` alongside existing `/checkpoint` alias at #70 in Session tag) |

---

## [2026-04-18 07:54 PM PKT] Claude Code v2.1.114

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/recap` to Session tag — Generate a one-line summary of the current session on demand (v2.1.108) | ✅ COMPLETE (added as #72 in Session tag, count updated 70 → 75) |
| 2 | HIGH | New Command | Add `/focus` to Config tag — Toggle the focus view showing only last prompt, tool-call summary, and final response (v2.1.110) | ✅ COMPLETE (added as #8 in Config tag) |
| 3 | HIGH | New Command | Add `/tui [default\|fullscreen]` to Config tag — Set the terminal UI renderer and relaunch with conversation intact (v2.1.110) | ✅ COMPLETE (added as #17 in Config tag) |
| 4 | HIGH | New Command | Add `/ultrareview [PR]` to Project tag — Run a deep, multi-agent code review in a cloud sandbox (v2.1.111) | ✅ COMPLETE (added as #56 in Project tag) |
| 5 | HIGH | New Command | Add `/heapdump` to Debug tag — Write a JavaScript heap snapshot and memory breakdown to `~/Desktop` for diagnosing high memory usage | ✅ COMPLETE (added as #28 in Debug tag) |
| 6 | HIGH | Changed Description | Revert `/review` from deprecated → live built-in per official docs ("Review a pull request locally in your current session. For a deeper cloud-based review, see `/ultrareview`") — reverses v2.1.74 update | ✅ COMPLETE (updated description at #53 in Project tag, now references `/ultrareview`) |
| 7 | MED | Changed Description | Update `/effort` description — official now lists `xhigh` level and opens interactive slider with no args (v2.1.111) | ✅ COMPLETE (updated arg hint to include `xhigh` and description to mention interactive slider) |
| 8 | MED | Changed Description | Update `/theme` description — official adds "Auto (match terminal)" option (v2.1.111) | ✅ COMPLETE (added "Auto (match terminal)" to description at #16 in Config tag) |
| 9 | MED | Changed Description | Update `/model` description — official notes it warns before switching mid-conversation (v2.1.108) | ✅ COMPLETE (added mid-conversation warning detail at #46 in Model tag) |
| 10 | MED | New Alias | Add `/routines` alias to `/schedule` command per official docs | ✅ COMPLETE (added `Alias: /routines` at #64 in Remote tag) |

---

## [2026-04-24 12:29 AM PKT] Claude Code v2.1.118

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `arguments` to frontmatter table — named positional arguments for `$name` substitution (count 14 → 15) | ✅ COMPLETE (added after `argument-hint`, count updated 14 → 15) |
| 2 | HIGH | Changed Description | Update `/cost` — now just an alias for `/usage` | ✅ COMPLETE (description simplified to "Alias for `/usage`") |
| 3 | HIGH | Changed Description | Update `/stats` — now alias for `/usage`, opens Stats tab | ✅ COMPLETE (description updated to "Alias for `/usage`. Opens on the Stats tab") |
| 4 | HIGH | Changed Description | Update `/usage` — canonical command absorbing `/cost` and `/stats`; note aliases | ✅ COMPLETE (expanded to "Show session cost, plan usage limits, and activity stats. `/cost` and `/stats` are aliases") |
| 5 | MED | Changed Argument | Update `/voice` signature to `/voice [hold\|tap\|off]` | ✅ COMPLETE (signature and description updated) |
| 6 | MED | Changed Description | Update `/theme` — add custom themes support (`~/.claude/themes/`, plugins, "New custom theme…") | ✅ COMPLETE (custom themes detail added to description) |
| 7 | MED | Changed Description | Update `/terminal-setup` — replace terminal list (drop Warp; add Cursor, Windsurf, Zed) | ✅ COMPLETE (terminal list replaced: VS Code, Cursor, Windsurf, Alacritty, Zed) |
| 8 | LOW | Changed Description | Update `/effort` — note that `max` level is session-only | ✅ COMPLETE (added "(session-only)" qualifier to `max` in description) |

---

## [2026-04-26 01:10 PM PKT] Claude Code v2.1.119

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/branch` — add `CLAUDE_CODE_FORK_SUBAGENT` env-var note explaining `/fork` divergence (v2.1.117) | ✅ COMPLETE (appended fork-subagent note to description at #67 in Session tag) |
| 2 | MED | Changed Description | Update `/focus` — add "Only available in fullscreen rendering" qualifier (v2.1.110) | ✅ COMPLETE (appended fullscreen-only qualifier at #8 in Config tag) |
| 3 | MED | Changed Description | Update `/skills` — add "Press `t` to sort by token count" (v2.1.110/111) | ✅ COMPLETE (appended sort-by-token-count detail at #42 in Extensions tag) |
| 4 | MED | Changed Description | Update `/clear` — reword to contrast with `/compact` per official docs | ✅ COMPLETE (replaced description with "Start a new conversation with empty context… use `/compact` instead" at #69 in Session tag) |
| 5 | LOW | Scope Decision | 6 bundled skills (`/batch`, `/claude-api`, `/debug`, `/fewer-permission-prompts`, `/loop`, `/simplify`) listed in upstream unified table but excluded per report scope | ❌ INVALID (recurring from v2.1.107 — user previously chose to keep report scoped to built-in commands only) |

---

## [2026-04-29 12:50 AM PKT] Claude Code v2.1.121

No priority action items — report is fully in sync with official documentation (15 frontmatter fields, 75 built-in commands).

---

## [2026-05-01 03:31 PM PKT] Claude Code v2.1.126

No priority action items — report is fully in sync with official documentation (15 frontmatter fields, 75 built-in commands).

---

## [2026-05-12 11:39 PM PKT] Claude Code v2.1.139

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/background [prompt]` to Session tag — Detach current session to run as a background agent. Alias: `/bg` | ✅ COMPLETE (added as #69 in Session tag, count updated 75 → 80) |
| 2 | HIGH | New Command | Add `/goal [condition\|clear]` to Session tag — Claude keeps working across turns until condition met (v2.1.139) | ✅ COMPLETE (added as #75 in Session tag) |
| 3 | HIGH | New Command | Add `/radio` to Config tag — Open Claude FM lo-fi radio in your browser | ✅ COMPLETE (added as #12 in Config tag) |
| 4 | HIGH | New Command | Add `/scroll-speed` to Config tag — Adjust mouse wheel scroll speed interactively (v2.1.139) | ✅ COMPLETE (added as #14 in Config tag) |
| 5 | HIGH | New Command | Add `/stop` to Session tag — Stop the current background session; transcript and worktree are kept | ✅ COMPLETE (added as #80 in Session tag) |
| 6 | LOW | Scope Decision | 6 bundled skills (`/batch`, `/claude-api`, `/debug`, `/fewer-permission-prompts`, `/loop`, `/simplify`) listed in upstream unified table but excluded per report scope | ❌ INVALID (recurring from v2.1.107 and v2.1.119 — user previously chose to keep report scoped to built-in commands only) |

---

## [2026-05-21 12:06 AM PKT] Claude Code v2.1.145

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Renamed Command | Rename `/extra-usage` → `/usage-credits` in Context tag (v2.1.144); keep `/extra-usage` noted as previous name; re-sort within Context group (`e`→`u`) | ✅ COMPLETE (renamed at #27 in Context tag, moved after `/usage`, rows 23–27 renumbered; count unchanged at 80) |
| 2 | MED | New Alias | Add `/share` alias to `/feedback` and broaden description to "Submit feedback, report a bug, or share your conversation. Aliases: `/bug`, `/share`" | ✅ COMPLETE (updated description at #29 in Debug tag) |
| 3 | LOW | Changed Value | Add `xhigh` to the `effort` frontmatter field's options list (`low`, `medium`, `high`, `xhigh`, `max`) | ✅ COMPLETE (added `xhigh` to effort field row; value-list sync, not a field add/remove) |
| 4 | LOW | Scope Decision | 9 bundled skills (`/batch`, `/claude-api`, `/debug`, `/fewer-permission-prompts`, `/loop`, `/run`, `/run-skill-generator`, `/simplify`, `/verify`) in upstream unified table excluded per report scope | ❌ INVALID (recurring from v2.1.107/119/139 — report intentionally scoped to built-in commands only) |

---

## [2026-05-25 04:25 PM PKT] Claude Code v2.1.150

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Scope Decision | 9 bundled skills (`/batch`, `/claude-api`, `/code-review`, `/debug`, `/fewer-permission-prompts`, `/loop`, `/run`, `/run-skill-generator`, `/verify`) in upstream unified table excluded per report scope; `/simplify` renamed → `/code-review` at v2.1.147 (still a bundled Skill, stays excluded) | ❌ INVALID (recurring from v2.1.107/119/139/145 — report intentionally scoped to built-in commands only) |

_No tracked drift: frontmatter fields 15/15 match official docs, built-in commands 80/80 match. Version badge bumped v2.1.145 → v2.1.150._

---

## [2026-06-01 12:03 AM PKT] Claude Code v2.1.158

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `disallowed-tools` to frontmatter table — tools removed from Claude's available pool while the skill/command is active; clears on next message (count 15 → 16) | ✅ COMPLETE (added after `allowed-tools`, heading updated 15 → 16) |
| 2 | HIGH | New Command | Add `/reload-skills` to Extensions tag — re-scan skill/command directories so on-disk changes apply without restart; reports counts added/removed (count 80 → 81) | ✅ COMPLETE (added as #44 after `/reload-plugins`, downstream rows renumbered) |
| 3 | HIGH | New Command | Add `/workflows` to Session tag — open the workflow progress view to watch, pause, resume, or save running and completed workflows (count 81 → 82) | ✅ COMPLETE (added as #82 at end of Session group, count heading updated → 82) |

---

## [2026-06-01 11:08 AM PKT] Claude Code v2.1.159

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 82 built-in commands).

---

## [2026-06-02 11:07 AM PKT] Claude Code v2.1.160

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/effort` — add `ultracode` level (combines `xhigh` reasoning with automatic workflow orchestration; session-only); update signature from `auto` to `ultracode` as final listed level option (v2.1.160 renamed `workflow` → `ultracode`) | ✅ COMPLETE (updated signature and description at #47 in Model tag) |

---

## [2026-06-03 11:07 AM PKT] Claude Code v2.1.161

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 82 built-in commands).

---

## [2026-06-04 11:07 AM PKT] Claude Code v2.1.162

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/fork <directive>` to Session tag — Spawn a forked subagent that inherits the full conversation and works on the directive while you keep going (standalone since v2.1.161; previously alias of `/branch`) | ✅ COMPLETE (added as #76 in Session tag; alias reference removed from `/branch` row; downstream rows 76-82 renumbered to 77-83; count updated 82 → 83) |
| 2 | MED | Changed Description | Update `/terminal-setup` — replace "Windsurf" with "Devin Desktop" (renamed in v2.1.162) | ✅ COMPLETE (updated description at #17 in Config tag) |

---

## [2026-06-05 11:07 AM PKT] Claude Code v2.1.165

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 83 built-in commands).

---

## [2026-06-06 11:05 AM PKT] Claude Code v2.1.167

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 83 built-in commands).

---

## [2026-06-07 11:04 AM PKT] Claude Code v2.1.168

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 83 built-in commands).

---

## [2026-06-08 11:05 AM PKT] Claude Code v2.1.168

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 83 built-in commands).

---

## [2026-06-09 11:04 AM PKT] Claude Code v2.1.169

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/cd [path]` to Session tag — Move the session to a new working directory without breaking the prompt cache | ✅ COMPLETE (added as #73 in Session tag; downstream rows 73–83 renumbered to 74–84; count updated 83 → 84) |

---

## [2026-06-10 11:05 AM PKT] Claude Code v2.1.170

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/advisor [model\|off]` to Model tag — Enable or disable the advisor tool which consults a second model for guidance at key moments | ✅ COMPLETE (added as #47 in Model tag; downstream rows 47–84 renumbered 48–85; count updated 84 → 85) |

---

## [2026-06-11 11:09 AM PKT] Claude Code v2.1.173

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/review` — official docs updated cross-reference from `/ultrareview` to `/code-review ultra` | ✅ COMPLETE (updated description at #57 in Project tag) |
| 2 | MED | Changed Description | Update `/ultrareview` — official docs now note preferred invocation is `/code-review ultra`; `/ultrareview` remains as an alias | ✅ COMPLETE (updated description at #60 in Project tag) |

---

## [2026-06-12 11:08 AM PKT] Claude Code v2.1.175

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Argument | Update `/clear` — add `[name]` optional arg to label the previous conversation for retrieval via `/resume` | ✅ COMPLETE (updated signature and description at #75 in Session tag) |
| 2 | MED | Changed Argument | Update `/context` — add `[all]` optional arg to expand the full context breakdown | ✅ COMPLETE (updated signature and description at #21 in Context tag) |
| 3 | LOW | Changed Argument | Update `/cd` — change `[path]` (optional) to `<path>` (required) per official docs | ✅ COMPLETE (updated signature at #74 in Session tag) |
| 4 | LOW | Changed Description | Update `/color` — add "run without an argument to pick a random color" per official docs | ✅ COMPLETE (appended random-color note at #6 in Config tag) |
| 5 | LOW | Changed Description | Update `/remote-env` — reworded from "Configure the default remote environment for web sessions started with `--remote`" to "Choose the default environment for cloud agents" | ✅ COMPLETE (updated description at #67 in Remote tag) |

---

## [2026-06-13 11:07 AM PKT] Claude Code v2.1.176

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Scope Decision | 11 bundled skills/workflows (`/batch`, `/claude-api`, `/code-review`, `/debug`, `/deep-research`, `/fewer-permission-prompts`, `/loop`, `/run`, `/run-skill-generator`, `/simplify`, `/verify`) listed in upstream unified table but excluded per report scope; `/deep-research` (Workflow) appears for first time in findings | ❌ INVALID (recurring from v2.1.107/119/139/145/150 — report intentionally scoped to built-in commands only; `/deep-research` is a bundled Workflow and stays excluded) |

---

## [2026-06-14 11:06 AM PKT] Claude Code v2.1.176

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-15 11:09 AM PKT] Claude Code v2.1.176

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-16 11:08 AM PKT] Claude Code v2.1.178

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-17 11:08 AM PKT] Claude Code v2.1.179

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-18 11:06 AM PKT] Claude Code v2.1.181

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-19 11:13 AM PKT] Claude Code v2.1.183

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Argument | Update `/config` — add `[key=value ...]` argument hint; expand description to cover key=value syntax (v2.1.181), non-interactive and Remote Control support, and `/config help` shorthand key listing (v2.1.183) | ✅ COMPLETE (updated signature and description at #7 in Config tag) |
| 2 | MED | Changed Argument | Update `/mcp` — add `[reconnect <server>\|enable\|disable [<server>\|all]]` argument syntax and expand description with subcommand details | ✅ COMPLETE (updated signature and description at #41 in Extensions tag) |
| 3 | MED | Changed Argument | Update `/plugin` — add `[subcommand]` argument hint; expand description with subcommand list | ✅ COMPLETE (updated signature and description at #42 in Extensions tag) |
| 4 | MED | Changed Argument | Update `/reload-plugins` — add `[--force]` argument hint and description of prompt-cache invalidation warning | ✅ COMPLETE (updated signature and description at #43 in Extensions tag) |
| 5 | MED | Changed Argument | Update `/review` — add `[PR]` optional argument hint per official docs | ✅ COMPLETE (updated signature at #57 in Project tag) |
| 6 | MED | Changed Description | Update `/focus` — change "a summary of tool calls" → "a one-line tool-call summary with edit diffstats"; add "The selection persists across sessions; set `viewMode` in settings to override it."; remove "Useful for reducing visual noise during long sessions." | ✅ COMPLETE (updated description at #8 in Config tag) |
| 7 | MED | Changed Description | Update `/goal` — add "With no argument, shows the current or most recently achieved goal."; expand clear aliases to include `stop`, `off`, `reset`, `none`, `cancel` | ✅ COMPLETE (updated description at #79 in Session tag) |
| 8 | MED | Changed Description | Update `/skills` — add "Press `Space` to hide a skill from Claude or the `/` menu, then `Enter` to save" | ✅ COMPLETE (updated description at #45 in Extensions tag) |
| 9 | MED | Changed Description | Update `/background` — add "Pass a prompt to send one more instruction before detaching. Monitor the session with `claude agents`." | ✅ COMPLETE (updated description at #71 in Session tag) |
| 10 | MED | Changed Description | Update `/tasks` — reword from "List and manage background tasks. Alias: /bashes" to "View and manage everything running in the background. Also available as /bashes" | ✅ COMPLETE (updated description at #34 in Debug tag) |
| 11 | LOW | Changed Description | Update `/stop` — add "Only available while attached to a background session;" and "To detach without stopping, use `/exit` or press `←`" | ✅ COMPLETE (updated description at #84 in Session tag) |
| 12 | LOW | Changed Description | Update `/exit` — add "In an attached background session, this detaches and the session keeps running." | ✅ COMPLETE (updated description at #77 in Session tag) |
| 13 | LOW | Changed Description | Update `/resume` — add "As of v2.1.144, background sessions appear in the picker marked with `bg`." | ✅ COMPLETE (updated description at #82 in Session tag) |
| 14 | LOW | Changed Description | Update `/ultrareview` — add "Includes 3 free runs on Pro and Max, then requires usage credits"; trim "Produces a structured review with prioritized findings." | ✅ COMPLETE (updated description at #60 in Project tag) |
| 15 | LOW | Changed Description | Update `/usage` — add "On a Pro, Max, Team, or Enterprise plan, includes a breakdown of usage by skill, subagent, plugin, and MCP server." | ✅ COMPLETE (updated description at #26 in Context tag) |
| 16 | LOW | Changed Description | Update `/radio` — add "Prints the stream URL when no browser is available. Not available on Bedrock, Vertex, or Foundry" | ✅ COMPLETE (updated description at #12 in Config tag) |
| 17 | LOW | Changed Description | Update `/tui` — reword description; add "With no argument, prints the active renderer" | ✅ COMPLETE (updated description at #19 in Config tag) |
| 18 | LOW | Changed Description | Update `/team-onboarding` — expand with output format detail and Pro/Max plan share link feature | ✅ COMPLETE (updated description at #59 in Project tag) |

---

## [2026-06-20 11:05 AM PKT] Claude Code v2.1.183

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-21 11:05 AM PKT] Claude Code v2.1.185

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-22 11:07 AM PKT] Claude Code v2.1.185

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-23 11:06 AM PKT] Claude Code v2.1.186

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-24 11:06 AM PKT] Claude Code v2.1.187

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-25 11:07 AM PKT] Claude Code v2.1.191

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/model [model]` — docs now emphasize saving as default for new sessions; add `s` key for session-only switch | ✅ COMPLETE (updated description to match official docs) |
| 2 | MED | Changed Description | Update `/review [PR]` — docs now reference `/code-review` engine and note that no-argument invocation lists open PRs | ✅ COMPLETE (updated description to match official docs) |
| 3 | MED | Changed Description | Update `/install-github-app` — expanded to "Install the Claude GitHub App for a repository, with an optional step to set up GitHub Actions workflows and secrets" | ✅ COMPLETE (updated description to match official docs) |

---

## [2026-06-26 11:06 AM PKT] Claude Code v2.1.193

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-27 11:07 AM PKT] Claude Code v2.1.195

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Scope Decision | Review `when_to_use` field — present in report (count 16) but official reference table lists only 15 fields; field is still mentioned inline in docs under the `description` row | ✋ ON HOLD (field still referenced inline in official docs — not removing until it is explicitly absent from reference table) |

---

## [2026-06-28 11:06 AM PKT] Claude Code v2.1.195

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-29 11:07 AM PKT] Claude Code v2.1.195

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 85 built-in commands).

---

## [2026-06-30 11:07 AM PKT] Claude Code v2.1.196

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/design-login` to Auth tag — Authorize design-system access for `/design-sync` with your claude.ai account | ✅ COMPLETE (added as #1 in Auth tag; existing rows 1–85 renumbered to 2–86; count updated 85 → 86) |

---

## [2026-07-01 11:07 AM PKT] Claude Code v2.1.197

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-02 11:06 AM PKT] Claude Code v2.1.198

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-03 11:06 AM PKT] Claude Code v2.1.199

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/agents` — behavior changed in v2.1.198: now prints a reminder to ask Claude or edit `.claude/agents/`/`~/.claude/agents/` directly, rather than opening an interactive management UI | ✅ COMPLETE (updated description at #38 in Extensions tag) |

---

## [2026-07-04 11:06 AM PKT] Claude Code v2.1.201

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-05 11:06 AM PKT] Claude Code v2.1.201

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-06 11:07 AM PKT] Claude Code v2.1.201

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-07 11:06 AM PKT] Claude Code v2.1.202

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/review [PR]` — official docs dropped "same review engine" claim after v2.1.198 reverted multi-agent operation back to a fast single-pass review; users directed to `/code-review` for deeper analysis | ✅ COMPLETE (updated description at #58 in Project tag) |

---

## [2026-07-08 11:06 AM PKT] Claude Code v2.1.204

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-09 11:08 AM PKT] Claude Code v2.1.205

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-10 11:09 AM PKT] Claude Code v2.1.206

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-11 11:08 AM PKT] Claude Code v2.1.207

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/setup-vertex` — rename "Google Vertex AI" → "Google Cloud's Agent Platform" per official docs rebranding; retain `CLAUDE_CODE_USE_VERTEX=1` visibility note | ✅ COMPLETE (updated product name at #5 in Auth tag) |

---

## [2026-07-12 11:07 AM PKT] Claude Code v2.1.207

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-13 11:10 AM PKT] Claude Code v2.1.207

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Scope Decision | Review `/doctor` — reclassified as bundled Skill in v2.1.205 (exempt from `disableBundledSkills`); currently listed in report as built-in (row #29, Debug tag). If report scope is strictly built-in commands only, consider removing. | ✋ ON HOLD (command still exists and works; pending user decision on scope alignment) |
| 2 | LOW | Scope Decision | Review `/ultraplan` — official docs now classify as Workflow, not a built-in command; currently listed in report as built-in (row #54, Model tag). If report scope is strictly built-in commands only, consider removing. | ✋ ON HOLD (command still exists and works; pending user decision on scope alignment) |

---

## [2026-07-14 11:10 AM PKT] Claude Code v2.1.208

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 86 built-in commands).

---

## [2026-07-15 11:08 AM PKT] Claude Code v2.1.210

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/doctor` — reword to reflect bundled-Skill reclassification (v2.1.205) and add `Alias: /checkup` (v2.1.207) | ✅ COMPLETE (description updated and /checkup alias added at #29 in Debug tag) |
| 2 | LOW | Scope Decision | `/doctor` now a bundled Skill (v2.1.205) — report's own note excludes bundled skills, but `/doctor` is exempt from `disableBundledSkills`; consider whether to remove the row | ✋ ON HOLD (recurring from 2026-07-13 — factual updates applied above; removal decision pending user) |
| 3 | LOW | Scope Decision | `/ultraplan` classified as Workflow in official docs; currently listed at #54 in Model tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |

---

## [2026-07-16 11:07 AM PKT] Claude Code v2.1.211

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Scope Decision | `/doctor` now a bundled Skill (v2.1.205), exempt from `disableBundledSkills`; report footer excludes bundled skills — consider whether to remove row #29 from Debug tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |
| 2 | LOW | Scope Decision | `/ultraplan` classified as Workflow in official docs; currently listed at #54 in Model tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |

---

## [2026-07-17 11:08 AM PKT] Claude Code v2.1.212

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/subtask <directive>` to Session tag — in-session subagent behavior split from `/fork` in v2.1.212, which now copies the conversation to a background session (count 86 → 87) | ✅ COMPLETE (added as #86 in Session tag; `/workflows` renumbered to #87; count updated 86 → 87) |
| 2 | LOW | Scope Decision | `/doctor` now a bundled Skill (v2.1.205), exempt from `disableBundledSkills`; report footer excludes bundled skills — consider whether to remove row #29 from Debug tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |
| 3 | LOW | Scope Decision | `/ultraplan` classified as Workflow in official docs; currently listed at #54 in Model tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |

---

## [2026-07-18 11:09 AM PKT] Claude Code v2.1.214

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/bug [report]` to Debug tag — standalone command split from `/feedback` in v2.1.212; you choose how much session history to include and confirm on a consent screen; Alias: `/share` (count 87 → 88) | ✅ COMPLETE (added as #29 in Debug tag; all Debug-onward rows renumbered 30–88; count updated 87 → 88) |
| 2 | MED | Changed Description | Update `/feedback [report]` — removed `/bug` and `/share` aliases; description changed to "Send product feedback about Claude Code. Opens the same dialog as `/bug`" | ✅ COMPLETE (updated at #31 in Debug tag) |
| 3 | LOW | Scope Decision | `/doctor` now a bundled Skill (v2.1.205), exempt from `disableBundledSkills`; report footer excludes bundled skills — consider whether to remove row from Debug tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |
| 4 | LOW | Scope Decision | `/ultraplan` classified as Workflow in official docs; currently listed in Model tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |

---

## [2026-07-19 11:07 AM PKT] Claude Code v2.1.215

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 88 built-in commands).

---

## [2026-07-20 11:08 AM PKT] Claude Code v2.1.215

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 88 built-in commands).

---

## [2026-07-21 11:10 AM PKT] Claude Code v2.1.216

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/fork [prompt]` — v2.1.212 split changed behavior from "in-session forked subagent" to "copy conversation into a new background session and keep working here"; argument updated from `<directive>` to `[prompt]` | ✅ COMPLETE (updated signature and description at #80 in Session tag) |
| 2 | HIGH | Changed Description | Update `/subtask <task>` — v2.1.212 split moved the forked-subagent behavior here; official now reads "Spawn a forked subagent: a background subagent that inherits the full conversation and works on the task while you keep working. Its result returns to this conversation when it finishes."; argument updated from `<directive>` to `<task>` | ✅ COMPLETE (updated signature and description at #87 in Session tag) |

---

## [2026-07-22 11:07 AM PKT] Claude Code v2.1.217

No priority action items — report is fully in sync with official documentation (16 frontmatter fields, 88 built-in commands).

---

## [2026-07-23 11:11 AM PKT] Claude Code v2.1.218

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Command | Remove `/powerup` from Debug tag — absent from official docs in independent verification (two agent fetches + direct page check) | ✅ COMPLETE (removed row 34; rows 35–88 renumbered to 34–86; count updated 88 → 86) |
| 2 | HIGH | Removed Command | Remove `/remote-env` from Remote tag — absent from official docs in independent verification (two agent fetches + direct page check) | ✅ COMPLETE (removed row 69; downstream rows renumbered; count finalized at 86) |

---

## [2026-07-24 11:07 AM PKT] Claude Code v2.1.218

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `background` to frontmatter table — only applies with `context: fork`; set to `false` to wait for the forked subagent's result instead of running in the background; default `true`; requires v2.1.218+ (count 16 → 17) | ✅ COMPLETE (added after `agent` field; heading updated 16 → 17) |

---

## [2026-07-25 11:11 AM PKT] Claude Code v2.1.220

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Reinstated Command | Re-add `/powerup` to Config tag — confirmed present in official docs; was incorrectly removed in v2.1.218 run based on failed agent fetch (count 86 → 88) | ✅ COMPLETE (added as #12 in Config tag; downstream rows 12–86 renumbered 13–87) |
| 2 | HIGH | Reinstated Command | Re-add `/remote-env` to Remote tag — confirmed present in official docs; was incorrectly removed in v2.1.218 run based on failed agent fetch (count as above) | ✅ COMPLETE (added as #69 in Remote tag; downstream rows 69–87 renumbered 70–88; count finalized at 88) |
| 3 | MED | Changed Description | Update `/advisor` — remove `fable` from accepted model names; docs confirm `/advisor fable` is rejected since v2.1.210 | ✅ COMPLETE (updated description at #49 in Model tag; now lists `opus`, `sonnet` only) |
| 4 | LOW | Changed URL | Update Sources section — `https://code.claude.com/docs/en/slash-commands` now redirects to the Skills page; built-in commands moved to `https://code.claude.com/docs/en/commands` | ✅ COMPLETE (updated link text from "Slash Commands" to "Commands" and URL in Sources section) |
| 5 | LOW | Scope Decision | `/doctor` now a bundled Skill (v2.1.205), exempt from `disableBundledSkills`; report footer excludes bundled skills — consider whether to remove row from Debug tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |
| 6 | LOW | Scope Decision | `/ultraplan` classified as Workflow in official docs; currently listed at #55 in Model tag | ✋ ON HOLD (recurring from 2026-07-13 — pending user decision on scope alignment) |

---

## [2026-07-26 11:09 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 88 built-in commands).

---

## [2026-07-27 11:12 AM PKT] Claude Code v2.1.220

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Command | Remove `/doctor` from Debug tag — reclassified as bundled `[Skill]` since v2.1.205; report's own scope disclaimer excludes bundled skills; count updated 88 → 87 | ✅ COMPLETE (removed row 31; rows 32–88 renumbered 31–87; count heading updated to 87) |
| 2 | MED | Changed Argument | Update `/ultrareview` — argument hint changed from `[PR]` to `[PR or branch]` per official docs; branch name changes the comparison base | ✅ COMPLETE (updated at row 61 in Project tag) |

---

## [2026-07-28 11:11 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 87 built-in commands).

---

## [2026-07-29 11:13 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 87 built-in commands).

---

## [2026-07-30 11:15 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 87 built-in commands).

---

## [2026-07-31 11:11 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 87 built-in commands).

---

## [2026-08-01 11:13 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 87 built-in commands).

---

## [2026-08-02 11:11 AM PKT] Claude Code v2.1.220

No priority action items — report is fully in sync with official documentation (17 frontmatter fields, 87 built-in commands).

---

## [2026-08-07 11:22 AM PKT] Claude Code v2.1.224

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `metadata` to frontmatter table — free-form YAML map for own key-value data; Claude Code ignores the value (Agent Skills spec passthrough; count 17 → 20) | ✅ COMPLETE (added as 17th field before `hooks`; heading updated 17 → 20) |
| 2 | HIGH | New Field | Add `license` to frontmatter table — license covering the skill per Agent Skills spec; Claude Code accepts but does not act on it (count 17 → 20) | ✅ COMPLETE (added as 18th field) |
| 3 | HIGH | New Field | Add `compatibility` to frontmatter table — environment requirements per Agent Skills spec; accepts up to 500 characters; Claude Code accepts but does not act on it (count 17 → 20) | ✅ COMPLETE (added as 19th field) |
| 4 | HIGH | New Command | Add `/autocompact [auto\|<tokens>]` to Context tag — set the auto-compact window; pass a token count like `500k` or `auto` to reset; saves to settings; requires v2.1.221+ | ✅ COMPLETE (added as #23 in Context tag; downstream rows 23–87 renumbered 24–88; count updated 87 → 88) |
| 5 | HIGH | Changed Description | Update `/review [PR]` — alias of `/code-review` since v2.1.223; accepts diff, PR number, branch, or path; same effort levels and flags; `/code-review ultra` for deep review | ✅ COMPLETE (updated description at #59 in Project tag) |

---

## [2026-08-08 11:09 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Command | Remove `/ultraplan <prompt>` from Model tag — removed in v2.1.222 per changelog ("Removed ultraplan feature"); official docs row is a tombstone ("Removed. Use plan mode instead."); count updated 88 → 87 then 89 after additions | ✅ COMPLETE (removed row 55; Model tag renumbered; count finalized at 89) |
| 2 | HIGH | New Command | Add `/import [codex\|gemini] [--dry-run] [--yes]` to Config tag — bring configuration from other coding agents (Codex, Gemini CLI) into Claude Code; inserted alphabetically between `/focus` and `/keybindings`; requires v2.1.213+ (count 88 → 89) | ✅ COMPLETE (added as #10 in Config tag; downstream rows 10–88 renumbered 11–89; count updated to 89) |
| 3 | HIGH | New Command | Add `/list-agents` to Session tag — list subagents and other Claude Code sessions Claude can message; alias `/peers`; only available where cross-session messaging is enabled; requires v2.1.224+ (count +1 = 89) | ✅ COMPLETE (added as #82 in Session tag after `/goal`; downstream rows 82–88 renumbered 83–89) |
| 4 | LOW | Changed Description | Update `/security-review` — official docs tightened to "Reviews the diff between your branch and origin's default branch" and adds "Needs an `origin` remote" | ✅ COMPLETE (updated description at #60 in Project tag) |

---

## [2026-08-09 11:17 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | Update `/btw` — argument changed from `<question>` (required) to `[question]` (optional) since v2.1.212; without an argument, reopens overlay on most recent side question | ✅ COMPLETE (argument syntax and description updated at #75 in Session tag) |
| 2 | LOW | Changed Description | Update `/status` — add Session kind row detail (background job · attached / unattended / interactive, added v2.1.221) to description | ✅ COMPLETE (added Session kind info at #29 in Context tag) |
| 3 | LOW | Changed Description | Update `/skills` — add type-to-filter note; correct Space behavior from "hides a skill" to "cycles visibility (four states via skill overrides)" | ✅ COMPLETE (description updated to match official docs at #48 in Extensions tag) |

---

## [2026-08-10 11:26 AM PKT] Claude Code v2.1.226

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-11 11:20 AM PKT] Claude Code v2.1.227

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-12 11:22 AM PKT] Claude Code v2.1.228

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-13 11:22 AM PKT] Claude Code v2.1.229

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-14 11:18 AM PKT] Claude Code v2.1.232

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/advisor` — add `fable` model option (requires Fable 5 access) to accepted model names; introduced in v2.1.232 | ✅ COMPLETE (updated model list at #50 in Model tag) |
| 2 | MED | Changed Description | Update `/add-dir` — add Tab-completion on partial paths and note that a successful add runs `DirectoryAdded` hooks (v2.1.219+) | ✅ COMPLETE (updated description at #56 in Project tag) |
| 3 | MED | Changed Description | Update `/insights` — specify HTML report format, sessions scoped to this machine only, and "Not available in cloud sessions" | ✅ COMPLETE (updated description at #27 in Context tag) |
| 4 | MED | Changed Description | Update `/resume` — add note that a still-running background session cannot be resumed from the picker; must attach via `claude agents` or stop it first | ✅ COMPLETE (updated description at #85 in Session tag) |

---

## [2026-08-15 11:15 AM PKT] Claude Code v2.1.233

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-16 11:12 AM PKT] Claude Code v2.1.233

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-17 11:30 AM PKT] Claude Code v2.1.233

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-18 11:12 AM PKT] Claude Code v2.1.234

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-19 11:13 AM PKT] Claude Code v2.1.235

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/add-dir` — add mid-turn confirmation behavior introduced in v2.1.234 (asks to confirm the directory right away instead of queuing until turn end) | ✅ COMPLETE (additive detail appended to description at #56 in Project tag) |

---

## [2026-08-20 11:11 AM PKT] Claude Code v2.1.237

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-21 11:15 AM PKT] Claude Code v2.1.238

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 89 built-in commands).

---

## [2026-08-22 11:13 AM PKT] Claude Code v2.1.239

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/artifacts` to Session tag — list artifacts you own or that are shared with you, attach one to the session, open it in your browser, or copy its link; available where artifacts are; requires v2.1.208+; attaching with `Enter` requires v2.1.216 (count 89 → 90) | ✅ COMPLETE (added as #73 in Session tag; downstream rows 73–89 renumbered 74–90; count heading updated to 90) |
| 2 | HIGH | Changed Description | Update `/list-agents` — behavioral reversal in v2.1.239: agent-team teammates ARE now listed (previously absent); added "Teammate rows and the first line showing this session's own name require v2.1.239 or later" | ✅ COMPLETE (removed incorrect "agent-team teammates aren't listed" clause; updated description at #83 in Session tag) |

---

## [2026-08-23 11:10 AM PKT] Claude Code v2.1.241

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/auto-mode-setup` to Config tag — Draft `autoMode.environment` entries from project and recent sessions; requires Pro/Max/Team and v2.1.228+; on native Windows requires v2.1.233+ (count 90 → 91) | ✅ COMPLETE (added as #7 in Config tag, alphabetically before `/color`; downstream rows 7–90 renumbered 8–91; count heading updated to 91) |
| 2 | MED | Changed Argument | Update `/effort` signature from `[low\|medium\|high\|xhigh\|max\|ultracode]` to `[level\|auto\|status]`; add `status` subcommand that prints current level without opening picker; note `-p` mode works outside effort hold | ✅ COMPLETE (signature and description updated at #52 in Model tag) |

---

## [2026-08-25 11:16 AM PKT] Claude Code v2.1.245

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/rate-limit-options` to Context tag — show ways to keep working when a claude.ai usage limit blocks a request; doesn't appear in command menu, type it in full; wait-and-continue rows require v2.1.234+ (count 91 → 92) | ✅ COMPLETE (added as #29 in Context tag alphabetically between `/insights` and `/stats`; downstream rows 29–91 renumbered 30–92; count heading updated to 92) |

---

## [2026-08-26 11:25 AM PKT] Claude Code v2.1.246

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 92 built-in commands).

---

## [2026-08-27 11:20 AM PKT] Claude Code v2.1.247

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/permissions` — add Auto mode tab detail (view or edit classifier rules and review recent auto mode denials), added v2.1.246 | ✅ COMPLETE (description updated at #13 in Config tag) |
| 2 | MED | Changed Description | Update `/skills` — keybinding changed: `Space` **or** `Enter` cycles visibility; `Esc` saves and closes (was `Space` to cycle, `Enter` to save) | ✅ COMPLETE (description updated at #50 in Extensions tag) |

---

## [2026-08-28 11:19 AM PKT] Claude Code v2.1.250

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/usage-credits` — add Team/Enterprise path: members without billing access send a credits request to admin from the CLI (v2.1.248); add `DISABLE_EXTRA_USAGE_COMMAND=1` note | ✅ COMPLETE (description updated at #33 in Context tag) |

---

## [2026-08-29 11:12 AM PKT] Claude Code v2.1.251

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 92 built-in commands).

---

## [2026-08-30 11:11 AM PKT] Claude Code v2.1.251

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 92 built-in commands).

---

## [2026-08-31 11:21 AM PKT] Claude Code v2.1.251

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 92 built-in commands).

---

## [2026-09-01 11:20 AM PKT] Claude Code v2.1.252

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/radio` — remove "Not available on Bedrock, Vertex, or Foundry" restriction reversed by v2.1.251 changelog; official docs row now reads simply "Open Claude FM lo-fi radio in your browser. Prints the stream URL when no browser is available." | ✅ COMPLETE (restriction clause removed; description now matches official docs) |
| 2 | MED | Changed Description | Update `/usage` — generalize plan breakdown wording from "by skill, subagent, plugin, and MCP server" to "what counts against your plan limits" per official docs (v2.1.243 added Loops breakdown; v2.1.251 added Spend limit bar) | ✅ COMPLETE (description updated to match official docs) |
| 3 | LOW | Changed Description | Update `/effort` — add v2.1.252 detail about saving the selected level as the default for the current model | ✋ ON HOLD (agent flagged but no exact official docs text available to apply safely; defer to next run for verification) |

---

## [2026-09-02 11:15 AM PKT] Claude Code v2.1.258

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/usage-credits` — remove `DISABLE_EXTRA_USAGE_COMMAND=1` note no longer present in official docs | ✅ COMPLETE (deprecated env-var note removed) |
| 2 | LOW | Changed Description | Update `/skills` — filtering matches name, description, or source; drop "four states via skill overrides" phrasing; add cycling exclusions for plugin skills, `disable-model-invocation: true` skills, and managed `skillOverrides` entries | ✅ COMPLETE (description updated to match official docs) |
| 3 | LOW | Changed Description | Update `/subtask` — add v2.1.212+ requirement and "Not available when agent view is off" | ✅ COMPLETE (version requirement and availability note added) |
| 4 | LOW | Changed Description | Update `/scroll-speed` — add "Only available in fullscreen rendering" and "Not available in JetBrains terminals" | ✅ COMPLETE (availability qualifiers added) |
| 5 | LOW | Changed Description | Update `/tasks` — narrow scope to "background work in the current session, including subagents that have finished" | ✅ COMPLETE (description narrowed to match official docs) |
| 6 | LOW | Changed Description | Update `/effort` — v2.1.252 saving-as-default detail and v2.1.257 `s` key for session-only effort not yet in official docs table | ✋ ON HOLD (recurring from 2026-09-01 — official docs still do not include either detail; defer to next run) |

---

## [2026-09-03 11:16 AM PKT] Claude Code v2.1.259

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 92 built-in commands).

---

## [2026-09-04 11:07 AM PKT] Claude Code v2.1.260

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/desktop` — docs now specify "Requires macOS **or x64 Windows** and a **Claude subscription**" (added architecture constraint and subscription requirement) | ✅ COMPLETE (description updated at #66 in Remote tag) |
| 2 | MED | Changed Argument | Update `/review` — argument hint updated from `[PR]` to full `/code-review`-matching signature `[low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]`; description extended with reuse-last-level note | ✅ COMPLETE (command column and description updated at #61 in Project tag) |
| 3 | MED | Changed Description | Update `/ultrareview [PR or branch]` — docs now include "Pass a PR reference to review that pull request, or a branch name to change the comparison base." | ✅ COMPLETE (description updated at #64 in Project tag) |
| 4 | LOW | Changed Description | `/diff` — v2.1.260 changelog adds new fullscreen inline diff panel behavior; `/diff` now toggles it. Official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 5 | LOW | Changed Description | `/advisor` — v2.1.260 changelog adds text form (`/advisor`, `/advisor <model>`, `/advisor off`) for desktop app, Remote Control, and headless `-p`/SDK sessions. Official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 6 | LOW | Changed Description | `/cost` — v2.1.260 changelog adds likely-cause display for prompt-cache misses. Official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 7 | LOW | Changed Description | `/reload-plugins` — v2.1.260 changelog notes headless session availability. Official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 8 | LOW | Changed Description | `/effort` — v2.1.252 saving-as-default detail and v2.1.257 `s` key for session-only effort not yet in official docs table | ✋ ON HOLD (recurring from 2026-09-01/02 — official docs still do not include either detail; defer to next run) |

---

## [2026-09-05 11:11 AM PKT] Claude Code v2.1.261

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/skill-doctor` to Extensions tag — Show which loaded skills go unused and what each costs in context, so you can prune them; count updated 92 → 93 (v2.1.261) | ✅ COMPLETE (added as #50 in Extensions tag; downstream rows 51–93 renumbered) |
| 2 | MED | Changed Description | Update `/diff` — official docs now read "Review the changes in your working tree, including the edits Claude has made so far" (v2.1.260, resolves ON HOLD from 2026-09-04) | ✅ COMPLETE (description updated at #60 in Project tag) |
| 3 | LOW | Changed Description | `/advisor` — v2.1.260 changelog adds text form for desktop app, Remote Control, and headless sessions; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-09-04 — official docs still do not include this detail) |
| 4 | LOW | Changed Description | `/cost` — v2.1.260 changelog adds likely-cause display for prompt-cache misses; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-09-04 — official docs still do not include this detail) |
| 5 | LOW | Changed Description | `/reload-plugins` — v2.1.260 changelog notes headless session availability; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-09-04 — official docs still do not include this detail) |
| 6 | LOW | Changed Description | `/effort` — v2.1.252 saving-as-default detail and v2.1.257 `s` key for session-only effort not yet in official docs table | ✋ ON HOLD (recurring from 2026-09-01/02/04 — official docs still do not include either detail) |

---

## [2026-09-06 11:10 AM PKT] Claude Code v2.1.263

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/skill-doctor` — official docs now state "Requires Claude Code v2.1.252 or later and feature-flag fetching" rather than v2.1.261; corrects the version requirement and adds the feature-flag caveat | ✅ COMPLETE (requirement updated at #50 in Extensions tag) |

_No frontmatter or command drift (20 frontmatter fields, 93 built-in commands still in sync). Version badge bumped v2.1.261 → v2.1.263._

---

## [2026-09-07 11:20 AM PKT] Claude Code v2.1.263

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 93 built-in commands).

---

## [2026-09-08 11:16 AM PKT] Claude Code v2.1.263

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 93 built-in commands).

---

## [2026-09-09 11:17 AM PKT] Claude Code v2.1.266

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 93 built-in commands).

---

## [2026-09-10 11:11 AM PKT] Claude Code v2.1.267

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Argument | Update `/import` — add `cursor` as third import source (v2.1.265); update description to name Cursor explicitly and note `v2.1.265 or later` requirement | ✅ COMPLETE (command column updated from `[codex\|gemini]` to `[codex\|gemini\|cursor]`; description updated at #11 in Config tag) |
| 2 | MED | Changed Description | Update `/advisor` — in non-interactive (`-p`) and Remote Control modes, with no argument it prints the current advisor as text instead of opening the picker; requires v2.1.260 (resolves recurring ON HOLD from v2.1.260–v2.1.266 runs) | ✅ COMPLETE (non-interactive text-form note added at #53 in Model tag) |
| 3 | LOW | Changed Description | Update `/review` — `--comment` posts findings to GitHub PR review comments **or GitLab merge request notes** (v2.1.257+, reconfirmed in v2.1.267 docs) | ✋ ON HOLD (agent reported this from a compressed page section; defer to next run for independent re-verification before applying) |

---

## [2026-09-11 11:12 AM PKT] Claude Code v2.1.268

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Re-verify `/review` — `--comment` GitLab merge request note detail (ON HOLD from 2026-09-10) | ❌ INVALID (independent agent re-fetch of official docs at code.claude.com/docs/en/commands found no GitLab MR note detail; description matches report as-is; closing this ON HOLD) |

_No frontmatter or command drift (20 frontmatter fields, 93 built-in commands still in sync). Version badge bumped v2.1.267 → v2.1.268._

---

## [2026-09-12 11:09 AM PKT] Claude Code v2.1.269

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/output-style [name]` to Config tag — List and switch output styles, including over Remote Control and in cloud and other headless sessions | ✅ COMPLETE (added as #13 in Config tag; downstream rows 13–93 renumbered to 14–94; count updated 93 → 94) |

---

## [2026-09-13 11:08 AM PKT] Claude Code v2.1.270

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-14 11:09 AM PKT] Claude Code v2.1.270

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-15 11:11 AM PKT] Claude Code v2.1.272

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-16 11:10 AM PKT] Claude Code v2.1.273

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Type Correction | Update `allowed-tools` field type from `string` to `string/list` to match official docs and sibling field `disallowed-tools` | ✅ COMPLETE (type column updated; no description or field count change) |

_No frontmatter or command drift (20 frontmatter fields, 94 built-in commands still in sync). Version badge bumped v2.1.272 → v2.1.273._

---

## [2026-09-17 11:10 AM PKT] Claude Code v2.1.274

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Docs Gap | `/output-style [name]` present in report (row 13, Config tag) but absent from official commands reference table; CHANGELOG v2.1.269 explicitly adds it — docs-vs-changelog conflict | ✋ ON HOLD (keeping row per CHANGELOG sourcing; defer until official docs explicitly include or remove the command) |

_No frontmatter or command drift (20 frontmatter fields, 94 built-in commands still tracked). Version badge bumped v2.1.273 → v2.1.274._

---

## [2026-09-18 11:09 AM PKT] Claude Code v2.1.276

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-19 11:10 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | Update `/output-style` — docs use `[style]` as the argument placeholder; report uses `[name]` | ✋ ON HOLD (placeholder wording only; below drift threshold — defer to next run) |
| 2 | LOW | Changed Description | Update `/status` — v2.1.278 added "Auto mode server" row showing server-side classifier status | ✋ ON HOLD (exact official docs wording not available from raw source; defer to next run for verification) |
| 3 | LOW | Changed Description | Update `/plugin` — v2.1.275 added `--marketplace <source>` flag to `/plugin install` subcommand | ✋ ON HOLD (exact official docs wording not available from raw source; defer to next run for verification) |

---

## [2026-09-20 11:04 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | Update `/output-style` — confirmed in official docs: argument placeholder is `[style]` not `[name]`; apply fix (recurring from 2026-09-19 ON HOLD) | ✅ COMPLETE (argument updated from `[name]` to `[style]` at #13 in Config tag) |
| 2 | LOW | Changed Description | Update `/status` — v2.1.278 added "Auto mode server" row showing server-side classifier status | ✋ ON HOLD (official docs page truncated before reaching /status entry; unable to verify exact wording — defer to next run) |
| 3 | LOW | Changed Description | Update `/plugin` — v2.1.275 added `--marketplace <source>` flag to `/plugin install` subcommand | ✋ ON HOLD (official docs page truncated before reaching /plugin entry; unable to verify exact wording — defer to next run) |

---

## [2026-09-21 11:13 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/plugin` — v2.1.275 added `--marketplace <source>` flag to `/plugin install` subcommand (ON HOLD from 2026-09-19/20) | ❌ INVALID (agent spot-checked official docs; current description matches docs substance — no `--marketplace` flag present in reference table) |
| 2 | LOW | Changed Description | Update `/status` — v2.1.278 added "Auto mode server" row showing server-side classifier status (ON HOLD from 2026-09-20) | ✋ ON HOLD (agent confirmed official docs table does not yet reflect Auto mode server row; no drift to apply) |

_No frontmatter or command drift (20 frontmatter fields, 94 built-in commands still in sync). Version badge date bumped Sep 20 → Sep 21, 2026._

---

## [2026-09-22 11:10 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Docs Gap Resolved | `/output-style [style]` confirmed present in official commands reference table — closes ON HOLD from 2026-09-17 | ✅ COMPLETE (report row #13 already correct; docs gap is closed) |
| 2 | LOW | Changed Description | Update `/status` — v2.1.278 added "Auto mode server" row showing server-side classifier status | ✋ ON HOLD (recurring from 2026-09-21 — official docs still do not include Auto mode server row detail) |

_No frontmatter or command drift (20 frontmatter fields, 94 built-in commands still in sync). Version badge date bumped Sep 21 → Sep 22, 2026._

---

## [2026-09-23 11:15 AM PKT] Claude Code v2.1.280

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/feedback [report]` — without an argument, now opens a drafts queue of feedback Claude drafted, where you can review, edit, send, or discard them | ✅ COMPLETE (drafts queue behavior added to description at #36 in Debug tag) |
| 2 | MED | Changed Description | Update `/bug [report]` — on a third-party provider or without Anthropic credentials, writes a local archive under `~/.claude/feedback-bundles/`; in VS Code, opens the extension's own dialog (v2.1.229+) | ✅ COMPLETE (third-party and VS Code behavior added to description at #35 in Debug tag) |
| 3 | MED | Changed Description | Update `/heapdump` — hidden from the command menu (type in full); writes to home directory on Linux when no Desktop folder exists; privacy note about `.heapsnapshot` containing conversation and credentials | ✅ COMPLETE (visibility, Linux path, and privacy detail added to description at #37 in Debug tag) |
| 4 | MED | Changed Description | Update `/import` — not available on Bedrock, Agent Platform (Vertex), Foundry, Claude Platform on AWS, a Claude apps gateway, or with feature-flag fetching turned off | ✅ COMPLETE (availability restrictions added to description at #11 in Config tag) |
| 5 | MED | Changed Description | Update `/terminal-setup` — Apple Terminal enables Option+Enter for newlines and turns off the audible bell; iTerm2 turns on clipboard access so `/copy` works | ✅ COMPLETE (Apple Terminal and iTerm2 behavior added to description at #22 in Config tag) |
| 6 | LOW | Changed Description | Update `/output-style [style]` — add "Requires v2.1.269 or later" | ✅ COMPLETE (version requirement added to description at #13 in Config tag) |
| 7 | LOW | Changed Description | Update `/model [model]` — also works in `-p` mode with a model argument, applying for the current session only (v2.1.205+) | ✅ COMPLETE (non-interactive mode note added to description at #57 in Model tag) |
| 8 | LOW | Changed Description | Update `/rename [name]` — also works in `-p` mode (v2.1.205+); strips control and invisible characters and caps names at 200 characters (v2.1.221+) | ✅ COMPLETE (non-interactive mode and char-limit details added to description at #89 in Session tag) |
| 9 | LOW | Changed Description | Update `/usage-credits` — prints the URL when no browser can open, for example over SSH (v2.1.205+) | ✅ COMPLETE (SSH/no-browser URL note added to description at #34 in Context tag) |
| 10 | LOW | Changed Description | Update `/clear [name]` — the previous conversation can be restored from the rewind menu (v2.1.191+) | ✅ COMPLETE (rewind restore note added to description at #82 in Session tag) |
| 11 | LOW | Changed Description | Update `/status` — v2.1.278 added "Auto mode server" row showing server-side classifier status | ✋ ON HOLD (recurring from 2026-09-22 — official docs still do not include Auto mode server row detail) |

---

## [2026-09-24 11:13 AM PKT] Claude Code v2.1.281

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-25 11:13 AM PKT] Claude Code v2.1.282

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-26 11:14 AM PKT] Claude Code v2.1.283

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-27 11:14 AM PKT] Claude Code v2.1.283

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-28 11:15 AM PKT] Claude Code v2.1.283

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-09-29 11:15 AM PKT] Claude Code v2.1.284

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/effort` — ultracode changed from an effort level to a toggle (`ultracode [on\|off]`); update signature to `[level\|auto\|status\|ultracode [on\|off]]`; remove `ultracode` from levels list; add toggle behavior description (v2.1.284) | ✅ COMPLETE (signature and description updated at #55 in Model tag) |
| 2 | LOW | Changed Argument | `/mcp` — added `reconnect all` form in v2.1.284 to retry every failed MCP server at once; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 3 | LOW | Changed Description | `/rate-limit-options` — added to `/help` and command menu for claude.ai subscribers (v2.1.284 changelog); official docs table still says "Doesn't appear in the command menu" | ✋ ON HOLD (changelog-only — defer until official docs catch up) |

---

## [2026-09-30 11:15 AM PKT] Claude Code v2.1.285

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/rate-limit-options` — remove "Doesn't appear in the command menu; type it in full." clause; official docs confirmed command now appears in command menu for claude.ai subscribers (resolves ON HOLD from 2026-09-29) | ✅ COMPLETE (clause removed; description matches official docs) |

---

## [2026-10-01 11:14 AM PKT] Claude Code v2.1.286

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/resume` — remove "A still-running background session cannot be resumed from the picker — attach via `claude agents` or stop it first." clause; v2.1.285 reversed this behavior: resuming a running background session now attaches this terminal to it and moves your current conversation to the background | ✅ COMPLETE (clause replaced with new attach behavior description; description matches official docs) |

---

## [2026-10-02 11:13 AM PKT] Claude Code v2.1.287

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/mcp` — docs add non-interactive (`-p`) mode detail: running with no argument prints a text summary of server status (requires v2.1.205+) | ✅ COMPLETE (appended `-p` mode note to description at #47 in Extensions tag) |
| 2 | LOW | Changed Description | Update `/rename` — docs add two details: (a) if another live session uses the name, Claude Code applies a variant; (b) a name left empty after invisible characters are removed is rejected | ✅ COMPLETE (appended both details to description at #89 in Session tag) |
| 3 | LOW | Changed Description | `/mcp reconnect all` — v2.1.284 changelog adds `reconnect all` form; official docs argument hint still shows `reconnect <server>` | ✋ ON HOLD (recurring from 2026-09-29 — official docs still show `reconnect <server>` only) |

---

## [2026-10-03 11:13 AM PKT] Claude Code v2.1.288

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Argument | Update `/mcp` — official docs now show `reconnect (<server>\|all)` syntax; add `reconnect all` form to signature and description (resolves ON HOLD from 2026-09-29) | ✅ COMPLETE (signature updated from `reconnect <server>` to `reconnect (<server>\|all)`; description extended with `reconnect all` behavior at #47 in Extensions tag) |
| 2 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (changelog-only — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-04 11:14 AM PKT] Claude Code v2.1.289

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Argument | Update `/review` — add `[--max-findings n\|all\|default]` flag to signature (v2.1.288); `--max-findings` sets a per-run cap on findings reported; choice reused until `default` is passed | ✅ COMPLETE (signature updated at row #63 in Project tag) |
| 2 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-03 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-05 11:14 AM PKT] Claude Code v2.1.289

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-04 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-06 11:14 AM PKT] Claude Code v2.1.291

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-05 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-07 11:14 AM PKT] Claude Code v2.1.292

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-06 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-08 11:14 AM PKT] Claude Code v2.1.294

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-07 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-09 11:13 AM PKT] Claude Code v2.1.295

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-08 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-10 11:14 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-09 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-11 11:14 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/focus` — add Remote Control `[on\|off]` argument hint; add detail that from a Remote Control client, `on`/`off` changes focus view for the current session only without changing the saved selection (requires v2.1.281+); add subagent-count and notification-collapse detail for the tool-call summary; add VS Code extension note | ✅ COMPLETE (signature updated to `/focus [on\|off]`; description expanded at #10 in Config tag) |
| 2 | LOW | Changed Description | Update `/copy [N]` — picker now also appears when blockquotes are present (v2.1.295: "Added quoted text to the `/copy` picker, so a drafted message copies without its `>` markers"); update "When code blocks are present" to "When code blocks or blockquotes are present" | ✅ COMPLETE (description updated at #41 in Export tag) |
| 3 | LOW | Scope Decision | `/plugin-authoring` — present in official docs without [Skill] marker but self-describes as "a skill from a built-in plugin"; pending `/plugin` dependency | ❌ INVALID (bundled plugin skill — excluded per report's existing scope disclaimer, same as other bundled skills) |
| 4 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-10 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-12 11:14 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Scope Decision | `/plugin-authoring` — present in official docs without [Skill] marker but self-describes as "a skill from a built-in plugin" | ❌ INVALID (recurring from 2026-10-11 — bundled plugin skill, excluded per report's existing scope disclaimer) |
| 2 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-11 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-13 11:13 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-12 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-14 11:14 AM PKT] Claude Code v2.1.299

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-13 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-15 11:13 AM PKT] Claude Code v2.1.300

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-14 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-17 11:13 AM PKT] Claude Code v2.1.302

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-15 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-18 11:05 AM PKT] Claude Code v2.1.302

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-17 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-19 11:07 AM PKT] Claude Code v2.1.303

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-10-20 11:07 AM PKT] Claude Code v2.1.304

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/schedule [description]` — docs now say "cloud scheduled tasks, formerly routines" and add that you can ask about a scheduled task's recent runs; our description still said "routines" | ✅ COMPLETE (terminology updated and recent-runs detail added) |
| 2 | LOW | Changed Description | Update `/web-setup` — official docs dropped the sentence "`/schedule` prompts for this automatically if GitHub is not connected" | ✅ COMPLETE (sentence removed from description) |
| 3 | LOW | Changed Description | Update `/stop` — docs add that it can also stop "the one you send it to as a peek reply" | ✅ COMPLETE (peek-reply context added to description) |
| 4 | LOW | Changed Description | Update `/upgrade` — docs add "When the browser fails to open, the command shows a sign-in prompt without printing the URL" | ✅ COMPLETE (browser-failure detail added to description) |
| 5 | LOW | Scope Decision | `/plugin-authoring` — present in official docs without [Skill] marker but self-describes as "a skill from a built-in plugin" | ❌ INVALID (recurring — bundled plugin skill, excluded per report's existing scope disclaimer) |
| 6 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-18 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-21 11:07 AM PKT] Claude Code v2.1.306

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/design-login` — docs now note sign-in is for the standalone Claude Design site at claude.ai/design, which closes on December 14, 2026 | ✅ COMPLETE (closure date and site URL added to description) |
| 2 | HIGH | Changed Description | Update `/auto-mode-setup` — add Enterprise plan and Claude Console API key support on Bedrock, Vertex, Foundry, Claude apps gateway, and telemetry-disabled sessions (v2.1.283+) | ✅ COMPLETE (description updated from "Pro, Max, or Team" to include Enterprise and cloud provider availability) |
| 3 | MED | Changed Description | Update `/team-onboarding` — share link is for Team and Enterprise plans only; docs no longer list Pro or Max | ✅ COMPLETE (plan scope narrowed from "Pro, Max, Team, and Enterprise" to "Team and Enterprise") |
| 4 | LOW | Changed Description | Update `/resume` — add `(requires v2.1.285+)` version note for attaching to a running background session | ✅ COMPLETE (version qualifier added after agent-view note) |
| 5 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-20 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-22 11:08 AM PKT] Claude Code v2.1.308

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/color` — docs add "When Remote Control is connected, the color syncs to claude.ai/code. Also available in non-interactive mode (`-p`)" | ✅ COMPLETE (Remote Control sync and `-p` mode detail appended to description at #8 in Config tag) |
| 2 | LOW | Scope Decision | `/design consent` and `/design revoke` — appear in official docs without a Skill marker but are subcommands of `/design` (a bundled Skill); standalone Claude Design closes December 14, 2026 | ❌ INVALID (subcommands of a bundled Skill — excluded per report's existing scope disclaimer, same as other bundled skill subcommands; `/design-login` already covers the Auth tag for this product) |
| 3 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-21 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-23 11:08 AM PKT] Claude Code v2.1.309

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/config` — fix `/config help` to `/config --help` per official docs | ✅ COMPLETE (updated at row #9 in Config tag) |
| 2 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-22 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-24 11:05 AM PKT] Claude Code v2.1.310

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/auto-mode-setup` — restructure version requirements per updated official docs: Pro/Max/Team need v2.1.228+ (v2.1.233+ on native Windows), Enterprise and Console API keys need v2.1.283+ (no longer grouped with v2.1.228 tier); remove "Also available on Bedrock/Vertex/Foundry…" clause no longer present in docs; add missing-command troubleshooting note | ✅ COMPLETE (description restructured to match official docs) |
| 2 | LOW | Changed Description | `/autocompact` — v2.1.288 changelog notes setting now saves per model, so each model keeps its own compact window when switching | ✋ ON HOLD (recurring from 2026-10-23 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-25 11:07 AM PKT] Claude Code v2.1.310

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Description Sync | Sync frontmatter field descriptions (16 fields updated: name, description, argument-hint, disable-model-invocation, user-invocable, paths, allowed-tools, disallowed-tools, model, effort, context, agent, background, shell, metadata, hooks) | ✅ COMPLETE (synced all updated field descriptions to match official skills.md frontmatter reference) |
| 2 | HIGH | Description Sync | Sync command descriptions (43+ commands updated across all tag groups) | ✅ COMPLETE (synced all updated command descriptions to match official commands docs) |
| 3 | LOW | Scope Decision | `/design consent` and `/design revoke` as separate commands | ❌ INVALID (bundled subcommands of the /design skill, not standalone built-in commands — recurring from 2026-10-22) |
| 4 | LOW | Changed Description | `/autocompact` per-model saving feature | ✋ ON HOLD (recurring from 2026-10-24 — official docs table not yet updated; defer until docs catch up) |

---

## [2026-10-26 11:07 AM PKT] Claude Code v2.1.310

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-10-27 11:05 AM PKT] Claude Code v2.1.311

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 94 built-in commands).

---

## [2026-10-28 11:06 AM PKT] Claude Code v2.1.312

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/plugin [subcommand]` — docs add that Claude Code can activate a plugin during install; install summary says whether it did or whether to run `/reload-plugins` | ✅ COMPLETE (auto-activation note appended to description at #48 in Extensions tag) |
| 2 | LOW | Changed Description | Update `/setup-bedrock` — docs say "Hidden from the command menu until `CLAUDE_CODE_USE_BEDROCK=1` is set; type it in full" instead of "Only visible when... is set" | ✅ COMPLETE (wording updated and "type it in full" added at #4 in Auth tag) |
| 3 | LOW | Changed Description | Update `/setup-vertex` — docs say "Hidden from the command menu until `CLAUDE_CODE_USE_VERTEX=1` is set; type it in full" instead of "Only visible when... is set" | ✅ COMPLETE (wording updated and "type it in full" added at #5 in Auth tag) |
| 4 | LOW | Changed Description | Update `/config` — drop "From v2.1.181," version qualifier (no longer in docs); add `/config thinking=false` as a third example | ✅ COMPLETE (qualifier removed and thinking=false example added at #9 in Config tag) |
| 5 | LOW | Changed Description | Update `/keybindings` — docs say "Open your keyboard shortcuts file"; report said "Open or create your keybindings configuration file" | ✅ COMPLETE (description updated at #12 in Config tag) |
| 6 | LOW | Changed Description | Update `/usage-credits` — docs now say "opens billing settings in your browser"; Team/Enterprise non-billing users "confirm in a dialog that the request notifies their admins" (not "from the CLI instead of opening the browser") | ✅ COMPLETE (description reframed at #34 in Context tag) |
| 7 | LOW | Changed Description | Update `/effort` — add "on v2.1.205 or later" to "Works in `-p`" version qualifier | ✅ COMPLETE (version qualifier added at #55 in Model tag) |
| 8 | LOW | Changed Description | Update `/fast` — docs add "Availability in non-interactive mode with `-p` is limited." | ✅ COMPLETE (note appended to description at #56 in Model tag) |
| 9 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring from 2026-10-27 — official docs table not yet updated; defer until docs catch up) |

## [2026-10-29 11:08 AM PKT] Claude Code v2.1.312

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/design consent`, `/design revoke` to Auth tag — Grant Claude access to Claude Design (claude.ai/design), or withdraw it; reverses INVALID determinations from 2026-10-22 and 2026-10-25 based on current agent finding that these are standalone built-in commands, not subcommands of the bundled `/design` skill; count updated 94 → 95 | ✅ COMPLETE (added as row #1 in Auth tag; all rows renumbered 1–94 → 2–95) |
| 2 | MED | Changed Argument | Update `/focus` — revert signature from `/focus [on\|off]` back to plain `/focus`; the `[on\|off]` argument is documented in the description for Remote Control clients only (v2.1.281+), not as a general top-level signature; reverses the signature change applied in the 2026-10-11 run | ✅ COMPLETE (command column updated at row #11 in Config tag; description unchanged) |

---

## [2026-10-30 11:09 AM PKT] Claude Code v2.1.314

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/restart` to Session tag — restart Claude Code and resume session to apply update; Alias: `/update`; missing since v2.1.288; count updated 95 → 96 | ✅ COMPLETE (added as #91 in Session tag between `/rename` and `/resume`; downstream rows 91–95 renumbered 92–96; count heading updated to 96) |
| 2 | MED | Changed Description | Update `/usage-credits` — reworded to "Configure usage credits, or request them from your admin, when you hit a limit"; Team/Enterprise members send a request from the CLI; URL print note now includes v2.1.205 requirement explicitly | ✅ COMPLETE (description updated at #35 in Context tag) |
| 3 | MED | Changed Description | Update `/terminal-setup` — remove "Only visible in terminals that need it, like" clause; adopt official imperative wording "Install a Shift+Enter keybinding for newlines in VS Code, Cursor…" | ✅ COMPLETE (description updated at #23 in Config tag) |
| 4 | MED | Changed Description | Update `/effort` — remove "at the current level", historical v2.1.284 notes ("The `on` and `off` arguments… `Invalid argument`"), and the "Before v2.1.242, Claude Code decided from a feature flag…" sentence | ✅ COMPLETE (description trimmed at #56 in Model tag) |
| 5 | MED | Changed Description | Update `/model` — simplify "Before v2.1.242, Claude Code decided from a feature flag…" to "Before v2.1.242, it could wait." | ✅ COMPLETE (description updated at #58 in Model tag) |
| 6 | LOW | Changed Description | Update `/advisor` — "Fable 5 access" → "Fable access"; non-interactive scope reworded to "In a session without an interactive terminal, or over Remote Control" | ✅ COMPLETE (description updated at #55 in Model tag) |
| 7 | LOW | Changed Description | Update `/artifacts` — drop v2.1.208/v2.1.216 version requirements no longer in official docs | ✅ COMPLETE (version qualifiers removed at #78 in Session tag) |
| 8 | LOW | Changed Description | Update `/design-login` — add "Sign in with `/design-login` whenever `/design-sync` or `/design consent` tells you to"; "closes on" → "closes by December 14, 2026" | ✅ COMPLETE (description updated at #2 in Auth tag) |
| 9 | LOW | Changed Description | Update `/insights` — reword to "including which projects you work in, how you use Claude Code, where things go wrong, and features to try" per official docs | ✅ COMPLETE (description updated at #30 in Context tag) |
| 10 | LOW | Changed Description | Update `/bug` — add "When you are signed in on a first-party connection, the report goes to Anthropic" and "a local archive you forward yourself" | ✅ COMPLETE (description updated at #36 in Debug tag) |
| 11 | LOW | Changed Description | Update `/fork` — add "except when the copy edits in place" to worktree instruction | ✅ COMPLETE (description updated at #86 in Session tag) |
| 12 | LOW | Changed Description | Update `/skills` — add "to Claude and the `/` menu" to cycling text; add `--settings` flag to exclusion list | ✅ COMPLETE (description updated at #53 in Extensions tag) |
| 13 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-10-31 11:05 AM PKT] Claude Code v2.1.316

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Add "Ultra" plan tier to `/privacy-settings` — docs now say "Pro, Max, and Ultra plan subscribers" | ✅ COMPLETE (updated at #17 in Config tag) |
| 2 | MED | Changed Description | Add "Ultra" plan tier to `/usage` — docs now say "Pro, Max, Ultra, Team, or Enterprise plan" | ✅ COMPLETE (updated at #34 in Context tag) |
| 3 | MED | Changed Description | Add "Ultra" plan tier to `/restart` — docs now say "Pro, Max, or Ultra plan" | ✅ COMPLETE (updated at #91 in Session tag) |
| 4 | MED | Changed Description | Add "Ultra" plan tier to `/auto-mode-setup` — docs now say "Pro, Max, Ultra, and Team plans" | ✅ COMPLETE (updated at #8 in Config tag) |
| 5 | MED | Changed Description | Update `/effort` — docs add `(requires v2.1.284 or later)` qualifier to the `ultracode on`/`ultracode off` arguments | ✅ COMPLETE (qualifier added at #56 in Model tag) |
| 6 | MED | Changed Description | Update `/install-github-app` — docs add "Walks you through selecting a repo and configuring the integration" | ✅ COMPLETE (added walkthrough sentence at #70 in Remote tag) |
| 7 | MED | Changed Description | Update `/team-onboarding` — docs add "a teammate can paste as a first message to get set up quickly" | ✅ COMPLETE (added paste-detail at #66 in Project tag) |
| 8 | LOW | Changed Description | Update `/clear` — docs clarify that restoring from the rewind menu works "in the same Claude Code process, via the previous-session entry" | ✅ COMPLETE (clarification added at #83 in Session tag) |
| 9 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-01 11:05 AM PKT] Claude Code v2.1.316

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/ultrareview` — docs now say "Includes 3 free runs on Pro, Max, and Ultra"; report still said "Pro and Max" | ✅ COMPLETE (added "Ultra" to free-runs list at #67 in Project tag) |
| 2 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-02 11:07 AM PKT] Claude Code v2.1.316

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge date bumped Nov 1 → Nov 2, 2026._

---

## [2026-11-03 11:05 AM PKT] Claude Code v2.1.317

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge bumped v2.1.316 → v2.1.317._

---

## [2026-11-04 11:06 AM PKT] Claude Code v2.1.318

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/auto-mode-setup` — "Pro, Max, Ultra, and Team plans require v2.1.228..." → "On a Pro, Max, Ultra, or Team plan, requires Claude Code v2.1.228 or later, or v2.1.233 or later on native Windows. On an Enterprise plan or with a Claude Console API key, requires v2.1.283 or later." | ✅ COMPLETE (description updated at #8 in Config tag) |
| 2 | LOW | Changed Description | Update `/design-login` — "Signs in to the standalone Claude Design site" → "This sign-in is for the standalone Claude Design site"; add migration guide link | ✅ COMPLETE (description updated at #2 in Auth tag) |
| 3 | LOW | Changed Description | Update `/permissions` — remove mid-turn sentences ("When you run it while Claude is responding..." and "Before v2.1.234, Claude Code queued..."); only "Alias: `/allowed-tools`" remains | ✅ COMPLETE (description updated at #15 in Config tag) |
| 4 | LOW | Changed Description | Update `/effort` — inline "(requires v2.1.284 or later)" in `ultracode off` sentence → split to separate sentence "The `on` and `off` arguments require Claude Code v2.1.284 or later. If you run `/effort` while Claude is working, see when the new level starts." | ✅ COMPLETE (description updated at #56 in Model tag) |
| 5 | LOW | Changed Description | Update `/review` — add "such as `/review 1234`"; "Accepts" → "and takes"; "reuses" → "the review reuses"; add "see Review locally with `/code-review` for the exact rules"; add "listing open PRs to pick from when run with no argument"; "same engine" → "same multi-agent engine" | ✅ COMPLETE (description updated at #64 in Project tag) |
| 6 | LOW | Changed Description | Update `/team-onboarding` — "and produces a markdown guide" → ". It produces a markdown guide a teammate can paste as a first message to get set up quickly." (split into two sentences) | ✅ COMPLETE (description updated at #66 in Project tag) |
| 7 | LOW | Changed Description | Update `/install-github-app` — add "To run Claude Code from GitLab pipelines, see GitLab CI/CD." at end | ✅ COMPLETE (description updated at #70 in Remote tag) |
| 8 | LOW | Changed Description | Update `/clear` — "restore it from the rewind menu (in the same Claude Code process, via the previous-session entry)" → "restore it from the rewind menu's previous-session entry, in the same Claude Code process" | ✅ COMPLETE (description updated at #83 in Session tag) |
| 9 | LOW | Changed Description | Update `/fork` — "Claude Code instructs the copy to create its own worktree..., except when the copy edits in place (requires...)" → "Except when the copy edits in place, Claude Code instructs it to create a worktree of its own...; the isolation instruction requires..." | ✅ COMPLETE (description updated at #86 in Session tag) |
| 10 | LOW | Changed Description | Update `/resume` — "Resuming a running background session attaches this terminal to it and moves your current conversation to the background —" → "Resuming one that is still running, from the picker or by ID or name, opens that session: your current conversation moves to the background and this terminal attaches to the running one." | ✅ COMPLETE (description updated at #92 in Session tag) |
| 11 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-06 11:05 AM PKT] Claude Code v2.1.318

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge date bumped Nov 04 → Nov 06, 2026._

---

## [2026-11-07 11:04 AM PKT] Claude Code v2.1.319

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge bumped v2.1.318 → v2.1.319._

---

## [2026-11-08 11:04 AM PKT] Claude Code v2.1.319

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge date bumped Nov 07 → Nov 08, 2026._

---

## [2026-11-09 11:10 AM PKT] Claude Code v2.1.319

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/advisor` — clarify that in non-interactive and Remote Control sessions you can pass a model name or `off` as an argument (not only print current state); requires v2.1.260 or later | ✅ COMPLETE (added "pass a model name or `off` to change it" to the non-interactive/RC sentence) |
| 2 | LOW | Changed Description | Update `/rename` — docs note that the control-character replacement and 200-character cap apply from every rename surface, including claude.ai and the Claude Code desktop app | ✅ COMPLETE (appended multi-surface note to description) |
| 3 | LOW | Changed Description | Update `/heapdump` — docs say outright not to share the `.heapsnapshot` file; strengthen phrasing from "Share only…" to "Do not share…" | ✅ COMPLETE (rephrased to lead with "Do not share the .heapsnapshot file") |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-10 11:08 AM PKT] Claude Code v2.1.322

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/usage` — add "Behind a Claude apps gateway that tracks spend, shows your spend through the gateway." (matches v2.1.319 changelog entry) | ✅ COMPLETE (gateway spend sentence appended to description at #34 in Context tag) |
| 2 | LOW | Changed Description | Update `/review` — docs dropped version-history sentence ("Before v2.1.223, /review was a separate command…; from v2.1.186 through v2.1.201…"); trimmed to match current docs | ✅ COMPLETE (history sentence removed from description at #64 in Project tag) |
| 3 | LOW | Changed Description | Update `/list-agents` — docs dropped version requirement ("Requires Claude Code v2.1.224 or later; earlier versions report Unknown command: /list-agents"); removed to match current docs | ✅ COMPLETE (version requirement removed from description at #88 in Session tag) |
| 4 | LOW | Scope Decision | `/plugin-authoring` — present in official docs without [Skill] marker but self-describes as "a skill from a built-in plugin" | ❌ INVALID (recurring — bundled plugin skill, excluded per report's existing scope disclaimer) |
| 5 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-11 11:05 AM PKT] Claude Code v2.1.322

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 96 built-in commands).

---

## [2026-11-12 11:09 AM PKT] Claude Code v2.1.322

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 96 built-in commands).

---

## [2026-11-13 11:05 AM PKT] Claude Code v2.1.323

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/stickers` — v2.1.323 changelog: changed to say the sticker pack is all claimed for now, instead of opening a page in the browser; official docs still say "Order Claude Code stickers" | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 2 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 3 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 4 | LOW | Changed Description | `/usage-credits` — v2.1.323 changelog: no longer gives a web address in cloud sessions or under Remote Control; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 5 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-14 11:05 AM PKT] Claude Code v2.1.325

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `/stickers` — "Order Claude Code stickers" → "Check Claude Code sticker availability" per official docs (v2.1.323; resolves ON HOLD from 2026-11-13) | ✅ COMPLETE (description updated at #22 in Config tag) |
| 2 | HIGH | Changed Description | Update `/upgrade` — add "in your browser"; reverse prior "without printing the URL" text to URL-print behavior: "the command prints the page's URL above its sign-in prompt. Printing the URL requires Claude Code v2.1.323 or later" per official docs (v2.1.323) | ✅ COMPLETE (description updated at #7 in Auth tag) |
| 3 | LOW | Changed Description | Update `/usage-credits` — remove "after confirming in a dialog that the request notifies their admins" (dialog detail no longer present in official docs; resolves ON HOLD from 2026-11-13) | ✅ COMPLETE (description updated at #35 in Context tag) |
| 4 | LOW | Changed Description | Update `/goal` — add "or the goal clears for another reason" at end of active-goal removal sentence per official docs | ✅ COMPLETE (description updated at #87 in Session tag) |
| 5 | LOW | Changed Description | Update `/theme` — change `"Auto (match terminal)"` to `` `auto` (match terminal) `` per official docs | ✅ COMPLETE (description updated at #24 in Config tag) |
| 6 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 8 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-15 11:03 AM PKT] Claude Code v2.1.325

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-14 — official docs still do not reflect this change) |
| 2 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-14 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge date bumped Nov 14 → Nov 15, 2026._

---

## [2026-11-16 11:05 AM PKT] Claude Code v2.1.325

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-15 — official docs still do not reflect this change) |
| 2 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-15 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge date bumped Nov 15 → Nov 16, 2026._

---

## [2026-11-17 11:05 AM PKT] Claude Code v2.1.326

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | `/add-dir` — remove "Before v2.1.234, Claude Code queued the command until the turn finished" historical note; rephrase mid-turn sentence to "If you run `/add-dir` while Claude is responding, Claude's next tool call can access the directory once you confirm the add" | ✅ COMPLETE (note removed; sentence reworded to match official docs) |
| 2 | LOW | Changed Description | `/status` — remove "Before v2.1.221, `/status` didn't show this row." historical note; now dropped from official docs | ✅ COMPLETE (note removed to match official docs) |
| 3 | LOW | Changed Description | `/security-review` — official docs updated: "pending changes on" → "the changes on", "and identifies" → "identifying", and new error reference added for `ambiguous argument` error | ✅ COMPLETE (wording and error reference updated at row #65 in Project tag) |
| 4 | LOW | Changed Description | `/advisor` — restructured to match official docs: formats Accepts list as separate sentences, removes "Use `off` to disable", and rewrites non-interactive sentence | ✅ COMPLETE (description updated at row #55 in Model tag) |
| 5 | LOW | Changed Description | `/goal` — move "or the goal clears for another reason" into the first sentence; remove it from end of last sentence per official docs | ✅ COMPLETE (restructured at row #87 in Session tag) |
| 6 | LOW | Scope Decision | `/plugin-authoring` — present in official docs without [Skill] marker but describes itself as "a skill from a built-in plugin" | ❌ INVALID (recurring — bundled plugin skill, excluded per report's existing scope disclaimer) |
| 7 | LOW | Scope Decision | `/deep-research` — marked [Workflow] in official docs, not a built-in command | ❌ INVALID (recurring — bundled workflow, excluded per report's existing scope disclaimer same as bundled skills) |
| 8 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-16 — official docs still do not reflect this change) |
| 9 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-16 — official docs still do not reflect this change) |
| 10 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-18 11:05 AM PKT] Claude Code v2.1.327

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | Update `/tui` — v2.1.327 changelog adds `/tui classic` as the name for the non-fullscreen renderer; docs still show `[default\|fullscreen]` signature | ✋ ON HOLD (changelog-only — official docs still show `[default\|fullscreen]`; defer until docs catch up) |
| 2 | LOW | Changed Argument | Update `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official table row not yet updated | ✋ ON HOLD (changelog-only — official docs do not yet show argument syntax; defer until docs catch up) |
| 3 | LOW | Changed Description | Update `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 4 | LOW | Changed Description | Update `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 5 | LOW | Changed Description | Update `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 6 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-17 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-17 — official docs still do not reflect this change) |
| 8 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge bumped v2.1.326 → v2.1.327._

---

## [2026-11-19 11:05 AM PKT] Claude Code v2.1.328

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | Update `/tui` — argument hint changed from `[default\|fullscreen]` to `[classic\|fullscreen]` per official docs (v2.1.327); `classic` requires v2.1.327 or later; `default` still works; description updated with `classic` availability note (resolves ON HOLD from 2026-11-18) | ✅ COMPLETE (signature and description updated at #25 in Config tag) |
| 2 | LOW | Scope Decision | `/plugin-authoring` — present in official docs without [Skill] marker but self-describes as "a skill from a built-in plugin" | ❌ INVALID (recurring — bundled plugin skill, excluded per report's existing scope disclaimer) |
| 3 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 8 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 9 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-20 11:05 AM PKT] Claude Code v2.1.329

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 2 | LOW | Changed Description | `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge bumped v2.1.328 → v2.1.329._

---

## [2026-11-21 11:04 AM PKT] Claude Code v2.1.330

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 2 | LOW | Changed Description | `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge bumped v2.1.329 → v2.1.330._

---

## [2026-11-22 11:04 AM PKT] Claude Code v2.1.330

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 2 | LOW | Changed Description | `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

_No frontmatter or command drift (20 frontmatter fields, 96 built-in commands still in sync). Version badge date bumped 2026-11-21 → 2026-11-22._

---

## [2026-11-23 11:05 AM PKT] Claude Code v2.1.330

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Update `/export [filename]` — docs add "and on v2.1.327 or later refuses one that already exists" to the filename behavior | ✅ COMPLETE (refuses-existing-file detail added to description at #43 in Export tag) |

---

## [2026-11-24 11:05 AM PKT] Claude Code v2.1.331

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/ship:review` to Project tag — Alias for `/code-review`; inserted alphabetically after `/security-review` (count 96 → 97) | ✅ COMPLETE (added as #66 in Project tag; downstream rows 66–96 renumbered 67–97; count heading updated 96 → 97) |
| 2 | MED | Changed Description | Update `/teleport` — official text now "Opens a picker, then loads the conversation"; removes "fetches the branch and conversation" (v2.1.329) | ✅ COMPLETE (updated description at #77 in Remote tag) |
| 3 | MED | Changed Description | Update `/terminal-setup` — Apple Terminal instruction changed from "enable Option+Enter for newlines and turn off the audible bell instead" to only "turn off the audible bell instead" (v2.1.329 fixed Terminal.app Option-as-Meta side effect) | ✅ COMPLETE (updated description at #23 in Config tag) |
| 4 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 8 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 9 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 10 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-25 11:05 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Changed Description | Update `model` field — applies only when you invoke the skill with `/name`; auto-invocation keeps the session model; with `context: fork` becomes the forked subagent's model for that invocation (v2.1.330) | ✅ COMPLETE (description updated to reflect v2.1.330 behavioral change per official docs) |
| 2 | MED | Changed Description | Update `effort` field — applies for the rest of the current turn only; does not override the `CLAUDE_CODE_EFFORT_LEVEL` env var; with `context: fork` sets the forked subagent's effort level for that invocation | ✅ COMPLETE (description updated to match official docs) |
| 3 | LOW | Changed Description | Update `agent` field — drop "(default: `general-purpose`)" per official docs | ✅ COMPLETE (default note removed) |
| 4 | LOW | Changed Description | Update `background` field — drop "Requires Claude Code v2.1.218 or later" per official docs | ✅ COMPLETE (version requirement note removed) |
| 5 | LOW | Changed Description | `/tasks` — v2.1.329 added this session's scheduled tasks, `/loop` wakeups, the goal, and conversation forks to the view; `x` stops one after asking; official docs table not yet updated | ✋ ON HOLD (changelog-only — defer until official docs catch up) |
| 6 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/install-github-app` — v2.1.327 changelog: now asks for confirmation before it changes a repository; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 8 | LOW | Changed Description | `/status` — v2.1.327 changelog: now includes a list of broken files; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 9 | LOW | Changed Description | `/config` — v2.1.327 changelog: now shows a note when other settings override a row; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |
| 10 | LOW | Changed Description | `/security-review` — v2.1.323 changelog: now asks before Claude runs the review; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 11 | LOW | Changed Description | `/logout` — v2.1.323 changelog: in a background session now signs out every session on the computer and ends the session; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-13 — official docs still do not reflect this change) |
| 12 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-11-27 11:04 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/config` — shorter text: "adjust preferences" (was "adjust theme, model, output style, and other preferences"); example changed to `/config verbose=true` (removed `/config thinking=false`); "though it can turn one off" removed; "you can set" → "it accepts" | ✅ COMPLETE (description updated at #10 in Config tag) |
| 2 | MED | Changed Description | Update `/permissions` — add "In the desktop app, edit your settings files instead." before alias | ✅ COMPLETE (description updated at #15 in Config tag) |
| 3 | MED | Changed Description | Update `/privacy-settings` — add "or get a link to them on claude.ai" to description | ✅ COMPLETE (description updated at #17 in Config tag) |
| 4 | MED | Changed Description | Update `/model` — replace "Once you confirm the switch, Claude Code applies the change without waiting for the current response to finish." with "See when the new model starts."; simplify `-p` wording | ✅ COMPLETE (description updated at #58 in Model tag) |
| 5 | MED | Changed Description | Update `/background` — add "While a `/ship` or `/steward` watch is on, see Messages during a watch." before alias | ✅ COMPLETE (description updated at #80 in Session tag) |
| 6 | LOW | Changelog Note | `/help <command>` added in v2.1.326 — official docs table still reads "Show help and available commands" with no mention of the argument | ✋ ON HOLD (official docs table not yet updated; defer until docs catch up) |

---

## [2026-11-28 11:04 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 97 built-in commands still in sync). Version badge date bumped 2026-11-27 → 2026-11-28._

---

## [2026-11-29 11:03 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 97 built-in commands still in sync). Version badge date bumped 2026-11-28 → 2026-11-29._

---

## [2026-11-30 11:05 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/plugin-authoring` to Extensions tag — Load the reference Claude works from to write a mod; skill from a built-in plugin, can be turned off in `/plugin`; requires v2.1.287+ (count 97 → 98) | ✅ COMPLETE (added as #50 in Extensions tag; downstream rows 50–97 renumbered 51–98; count heading updated 97 → 98) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |

## [2026-12-01 11:05 AM PKT] Claude Code v2.1.333

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 98 built-in commands). Version badge bumped v2.1.332 → v2.1.333.

---

## [2026-12-02 11:04 AM PKT] Claude Code v2.1.334

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 98 built-in commands still in sync). Version badge bumped v2.1.333 → v2.1.334._

---

## [2026-12-03 11:05 AM PKT] Claude Code v2.1.335

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/access` to Auth tag — open a read-only list of the verification programs your account is in, such as the Cyber Verification Program; count updated 98 → 99 | ✅ COMPLETE (added as #1 in Auth tag; all rows renumbered 1–98 → 2–99; count heading updated → 99) |
| 2 | MED | Changed Description | Update `/desktop` — platform restriction "macOS or x64 Windows" is out of date; ARM Windows (v2.1.334) and Linux desktop (v2.1.335) now supported | ✅ COMPLETE (replaced platform-specific text with requirements doc link at #72 in Remote tag) |
| 3 | MED | Changed Description | Update `/mcp` — argument syntax changed from `[reconnect (<server>\|all)\|enable\|disable [...]]` to `[(reconnect\|enable\|disable) (<server>\|all)]`; description reworded per official docs | ✅ COMPLETE (signature and description updated at #49 in Extensions tag) |
| 4 | MED | Changed Description | Update `/focus` — official docs dropped subagent-count detail, background-task-notification collapse detail, and VS Code extension toggle note | ✅ COMPLETE (description updated at #12 in Config tag) |
| 5 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring from 2026-11-18 — official docs still do not reflect this change) |

---

## [2026-12-04 11:04 AM PKT] Claude Code v2.1.336

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge bumped v2.1.335 → v2.1.336._

---

## [2026-12-05 11:04 AM PKT] Claude Code v2.1.337

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge bumped v2.1.336 → v2.1.337._

---

## [2026-12-06 11:04 AM PKT] Claude Code v2.1.337

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge date updated._

---

## [2026-12-07 11:04 AM PKT] Claude Code v2.1.337

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge date updated._

---

## [2026-12-08 11:04 AM PKT] Claude Code v2.1.339

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge bumped v2.1.337 → v2.1.339._

---

## [2026-12-09 11:04 AM PKT] Claude Code v2.1.340

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge bumped v2.1.339 → v2.1.340._

---

## [2026-12-10 11:04 AM PKT] Claude Code v2.1.341

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 99 built-in commands). Version badge bumped v2.1.340 → v2.1.341.

---

## [2026-12-11 11:04 AM PKT] Claude Code v2.1.345

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Renamed Command | `/release-notes` → `/changelog` per v2.1.345 changelog — official docs table still lists `/release-notes`; when docs catch up, update row 41 to `/changelog` with alias `/release-notes` and note "shows what's new since your last update; supports search" | ✋ ON HOLD (changelog-only — official docs still list `/release-notes`; defer until docs catch up) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

_No frontmatter or command drift (20 frontmatter fields, 99 built-in commands still in sync). Version badge bumped v2.1.341 → v2.1.345._

---

## [2026-12-12 11:04 AM PKT] Claude Code v2.1.346

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Renamed Command | Rename `/release-notes` → `/changelog` at row #41 in Debug tag — official docs now show `/changelog` as primary with `/release-notes` as alias; description updated to "Browse and search the release notes for each version. Requires Claude Code v2.1.345 or later. Alias: `/release-notes`"; resolves ON HOLD from 2026-12-11 | ✅ COMPLETE (row #41 updated to `/changelog`; count unchanged at 99; version badge bumped v2.1.345 → v2.1.346) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

---

## [2026-12-13 11:04 AM PKT] Claude Code v2.1.346

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 99 built-in commands). Version badge date bumped Dec 12 → Dec 13, 2026.

---

## [2026-12-14 11:04 AM PKT] Claude Code v2.1.346

No priority action items — report is fully in sync with official documentation (20 frontmatter fields, 99 built-in commands). Version badge date bumped Dec 13 → Dec 14, 2026.

---

## [2026-12-15 11:05 AM PKT] Claude Code v2.1.347

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/tags [tag=value ...\|clear]` to Context tag — in Enterprise organizations, choose up to five admin tags for the session's usage; requires v2.1.345+, claude.ai sign-in, feature-flag fetching, and admin-configured tag with predefined values; not available in cloud sessions (count 99 → 100) | ✅ COMPLETE (added as row #35 in Context tag between /status and /usage; downstream rows 35–99 renumbered 36–100; count heading updated to 100) |
| 2 | MED | Changed Description | Update `/design consent`, `/design revoke` — official docs now say "Manage your consent for Claude to access standalone Claude Design at claude.ai/design, which has closed" (site closed Dec 14, 2026) | ✅ COMPLETE (description updated at row #2 in Auth tag) |
| 3 | MED | Changed Description | Update `/design-login` — official docs now say "which has closed" instead of "closes by December 14, 2026" (site closed Dec 14, 2026) | ✅ COMPLETE (closure phrase updated at row #3 in Auth tag) |
| 4 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog: `/remote-control <message>` turns Remote Control on and sends a message; `/remote-control off` turns it off; official docs row unchanged | ✋ ON HOLD (changelog-only — defer until official docs table reflects new syntax) |
| 5 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |

---

## [2026-12-16 11:04 AM PKT] Claude Code v2.1.348

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/buddy` to Config tag — virtual pet feature Dec 15–Jan 3 UTC, requires Pro/Max/Ultra, v2.1.347+ in terminal fullscreen (count 100 → 101) | ✅ COMPLETE (added as #10 in Config tag; downstream rows 10–100 renumbered 11–101; count heading updated to 101) |
| 2 | MED | Changed Argument | Update `/review` — add `[--include-nits] [--include-pre-existing]` flags; v2.1.348 hides minor/pre-existing findings on Opus 5.5 and Fable below max effort | ✅ COMPLETE (signature updated at #68 in Project tag) |
| 3 | MED | Changed Description | Update `/plan` — changed from "Enter plan mode directly from the prompt" to "Have Claude write a plan before it starts the work, in plan mode or a sidebar" | ✅ COMPLETE (description updated at #64 in Model tag) |
| 4 | LOW | Changed Description | Update `/design-login` — ending updated: removed migration guide link, now "which has closed. Claude can still ask for it while you sync to a design system that moved" | ✅ COMPLETE (description updated at #3 in Auth tag) |
| 5 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>` for per-command help; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `/remote-control off` syntax; official docs row not yet updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288 changelog) not yet in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs table still not updated; defer until docs catch up) |

---

## [2026-12-18 11:03 AM PKT] Claude Code v2.1.352

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/notifications` to Session tag — lists session notifications (expiring login, MCP server needing sign-in); requires v2.1.348+ | ✅ COMPLETE (added in Session tag between /list-agents and /recap; renumbered) |
| 2 | HIGH | New Command | Add `/project [id\|address\|clear] [--save]` to Context tag — sets the claude.ai Project for session usage reports; requires v2.1.345+, Enterprise beta | ✅ COMPLETE (added in Context tag before /status; renumbered) |
| 3 | HIGH | Removed Command | Remove `/design consent`, `/design revoke` and `/design-login` — removed in v2.1.349 since standalone Claude Design has closed | ✅ COMPLETE (rows removed from Auth tag; count stays 101 after 2 adds and 2 removals) |
| 4 | MED | Changed Description | Update `/tags`, `/feedback`, `/plan` (adds `/plan open`), `/btw`, `/rename`, `/tui` descriptions to match official docs | ✅ COMPLETE (descriptions updated) |
| 5 | LOW | Changed Argument | Add `--stack` to `/review` flags (v2.1.352 `/code-review --stack`) | ✅ COMPLETE (flag added to signature) |
| 6 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 7 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 8 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-19 11:03 AM PKT] Claude Code v2.1.353

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Argument | Update `/plan` signature to `[open\|description]` to match official docs | ✅ COMPLETE (signature updated at #63 in Model tag) |
| 2 | MED | Changed Description | Update `/tui`, `/project`, `/tags`, `/feedback`, `/add-dir`, `/review` descriptions to match official docs (dropped "in beta", reworded default/classic, removed dropped sentences) | ✅ COMPLETE (descriptions updated; counts unchanged at 20 fields / 101 commands) |
| 3 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 4 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-20 11:04 AM PKT] Claude Code v2.1.353

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Changed Description | Update `/advisor` — docs now state "The advisor is deprecated and turns off starting in January 2027"; dropped picker / non-interactive sentences | ✅ COMPLETE (description updated at #58 in Model tag; counts unchanged at 20 fields / 101 commands) |
| 2 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 3 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-21 11:03 AM PKT] Claude Code v2.1.353

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-22 11:04 AM PKT] Claude Code v2.1.355

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Command | Add `/big-bets [area or idea]` to official table (Remote tag, requires v2.1.354+) | ✅ COMPLETE (added as #73; count 101 → 102; later rows renumbered) |
| 2 | MED | Changed Description | Update `/desktop` — drop "Requires a Claude subscription" (now available to API-key/Console sign-ins) | ✅ COMPLETE (description updated at #74) |
| 3 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 4 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 6 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-23 11:03 AM PKT] Claude Code v2.1.357

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Refresh `shell`, `disallowed-tools`, `paths` frontmatter descriptions to match current official docs wording | ✅ COMPLETE (3 descriptions updated; counts unchanged at 20 fields / 102 commands) |
| 2 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 3 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-24 11:03 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Refresh `/team-onboarding` ("can also return" a share link) and `/rewind` ("Aliases:") wording to match official docs | ✅ COMPLETE (2 descriptions updated; counts unchanged at 20 fields / 102 commands) |
| 2 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 3 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-25 11:04 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 24 → Dec 25, 2026._

---

## [2026-12-26 11:03 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 25 → Dec 26, 2026._

---

## [2026-12-27 11:03 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 26 → Dec 27, 2026._

---

## [2026-12-28 11:03 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Description | Trim `/fast` description to match condensed official docs wording | ✅ COMPLETE (description updated at #60; counts unchanged at 20 fields / 102 commands) |
| 2 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 3 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 5 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

---

## [2026-12-29 11:04 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 28 → Dec 29, 2026._

---

## [2026-12-30 11:04 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 29 → Dec 30, 2026._

---

## [2026-12-31 11:04 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 30 → Dec 31, 2026._

---

## [2027-01-01 11:03 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Dec 31, 2026 → Jan 1, 2027. Watch: `/buddy` is time-limited through Jan 3, 2027 and `/advisor` is documented as deprecated from January 2027; both still listed in docs._

---

## [2027-01-02 11:03 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Changed Argument | `/review` — official docs omit `--stack`, but v2.1.352 changelog added `/code-review --stack` | ❌ INVALID (docs lag changelog; `--stack` intentionally kept in signature) |
| 2 | LOW | Changed Argument | `/help` — v2.1.326 changelog adds `/help <command>`; official docs table not yet updated | ✋ ON HOLD (recurring since 2026-11-18 — official docs still do not reflect this change) |
| 3 | LOW | Changed Description | `/remote-control` — v2.1.347 changelog adds `/remote-control <message>` and `off`; docs row not updated | ✋ ON HOLD (recurring from 2026-12-15 — official docs still do not reflect this change) |
| 4 | LOW | Changed Description | `/autocompact` — per-model saving feature (v2.1.288) not in official docs table | ✋ ON HOLD (recurring since 2026-10-03 — official docs still not updated) |

_No frontmatter or command drift (20 frontmatter fields, 102 built-in commands still in sync). Version badge unchanged at v2.1.358; date bumped Jan 1 → Jan 2, 2027. Watch: `/buddy` window ends Jan 3, 2027 and `/advisor` is deprecated from January 2027; both still listed in docs. Docs removed `/design consent`, `/design revoke`, `/design-login` in v2.1.349 — never in our table._
