# Subagents Report — Changelog History

## Status Legend

| Status | Meaning |
|--------|---------|
| ✅ `COMPLETE (reason)` | Action was taken and resolved successfully |
| ❌ `INVALID (reason)` | Finding was incorrect, not applicable, or intentional |
| ✋ `ON HOLD (reason)` | Action deferred — waiting on external dependency or user decision |

---

## [2026-02-28 03:22 PM PKT] Claude Code v2.1.63

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Agents Table | Add `workflow-changelog-claude-agents-frontmatter-agent` to Agents in This Repository table | ✅ COMPLETE (added with model: opus, inherits all tools, no skills/memory) |
| 2 | HIGH | Agents Table | Fix presentation-curator skills column — add `presentation/` prefix to skill names | ✅ COMPLETE (updated to presentation/vibe-to-agentic-framework etc.) |
| 3 | MED | Field Documentation | Add note to `color` field that it is functional but absent from official frontmatter table | ✅ COMPLETE (added note about unofficial status in description column) |
| 4 | MED | Invocation Section | Expand invocation section with --agents CLI flag, /agents command, claude agents CLI, agent resumption | ✅ COMPLETE (added invocation methods table with 5 methods) |

---

## [2026-03-07 08:35 AM PKT] Claude Code v2.1.71

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Broken Link | Fix agent memory link to `reports/claude-agent-memory.md` | ✅ COMPLETE |
| 2 | HIGH | Changed Behavior | Update `tools` field description: `Task(agent_type)` → `Agent(agent_type)` (v2.1.63 rename) | ✅ COMPLETE |
| 3 | HIGH | Changed Behavior | Update invocation section: Task tool → Agent tool (v2.1.63 rename) | ✅ COMPLETE (updated heading, code example, and added rename note) |
| 4 | HIGH | Example Update | Update full-featured example: `Task(monitor, rollback)` → `Agent(monitor, rollback)` | ✅ COMPLETE |
| 5 | HIGH | Built-in Agent | Add `Bash` agent to Official Claude Agents table (model: inherit, purpose: terminal commands in separate context) | ✅ COMPLETE (added to table) |
| 6 | HIGH | Agents Table | Add `workflow-concepts-agent` to Agents in This Repository table (model: opus, color: green) | ✅ COMPLETE |
| 7 | HIGH | Agents Table | Add `workflow-claude-settings-agent` to Agents in This Repository table (model: opus, color: yellow) | ✅ COMPLETE |
| 8 | MED | Built-in Agent | Fix `statusline-setup` model: `inherit` → `Sonnet` | ✅ COMPLETE |
| 9 | MED | Built-in Agent | Fix `claude-code-guide` model: `inherit` → `Haiku` | ❌ NOT APPLICABLE (removed from table) |
| 10 | MED | Agents Table | Fix `weather-agent` color: `teal` → `green` | ✅ COMPLETE |
| 11 | MED | Invocation | Add `--agent <name>` CLI flag to invocation methods table | ✅ COMPLETE (added as first row in invocation methods table) |
| 12 | MED | Changed Behavior | Update line 147 text: "Task tool" → "Agent tool" in Official Claude Agents table header | ✅ COMPLETE (user rewrote header text) |
| 13 | MED | Cross-File | Update CLAUDE.md: `Task(...)` → `Agent(...)` references (lines 50-53, 61) | ✅ COMPLETE (updated orchestration section and tools field description) |

---

## [2026-03-12 12:17 PM PKT] Claude Code v2.1.74

No drift detected — report is fully in sync with official docs. All 13 frontmatter fields and 6 built-in agents match.

---

## [2026-03-13 04:21 PM PKT] Claude Code v2.1.74

No drift detected — report is fully in sync with official docs. All 13 frontmatter fields and 6 built-in agents match.

---

## [2026-03-15 12:50 PM PKT] Claude Code v2.1.76

No drift detected — report is fully in sync with official docs. All 13 frontmatter fields and 6 built-in agents match.

---

## [2026-03-17 12:42 PM PKT] Claude Code v2.1.77

No drift detected — report is fully in sync with official docs. All 13 frontmatter fields and 6 built-in agents match.

---

## [2026-03-18 11:41 PM PKT] Claude Code v2.1.78

No drift detected — report is fully in sync with official docs. All 13 frontmatter fields and 6 built-in agents match.

---

## [2026-03-19 11:56 AM PKT] Claude Code v2.1.79

No drift detected — report is fully in sync with official docs. All 13 frontmatter fields and 6 built-in agents match.

---

## [2026-03-20 08:35 AM PKT] Claude Code v2.1.80

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `effort` field to Frontmatter Fields table (string, optional — effort level override: `low`, `medium`, `high`, `max`) | ✅ COMPLETE (added between `background` and `isolation`, count updated 14→15) |

---

## [2026-03-21 09:07 PM PKT] Claude Code v2.1.81

No drift detected — report is fully in sync with official docs. All 15 frontmatter fields and 6 built-in agents match.

---

## [2026-03-23 09:49 PM PKT] Claude Code v2.1.81

No drift detected — report is fully in sync with official docs. All 15 frontmatter fields (14 official + 1 unofficial `color`) and 6 built-in agents match.

---

## [2026-03-25 08:07 PM PKT] Claude Code v2.1.83

No drift detected — report is fully in sync with official docs. All 15 frontmatter fields (14 official + 1 unofficial `color`) and 6 built-in agents match.

**Watch item:** `initialPrompt` was added in v2.1.83 changelog but has not yet appeared in the official docs' supported frontmatter fields table. When it does, the report will need updating.

---

## [2026-03-26 01:01 PM PKT] Claude Code v2.1.84

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `initialPrompt` to Frontmatter Fields table (string, optional — auto-submitted as first user turn when agent runs as main session agent via `--agent` or `agent` setting) | ✅ COMPLETE (added between `isolation` and `color`, count updated 15→16) |

---

## [2026-03-27 06:28 PM PKT] Claude Code v2.1.85

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields (15 official + 1 unofficial `color`) and 6 built-in agents match.

---

## [2026-03-28 06:00 PM PKT] Claude Code v2.1.86

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields (15 official + 1 unofficial `color`) and 6 built-in agents match.

---

## [2026-04-01 12:26 PM PKT] Claude Code v2.1.89

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields (15 official + 1 unofficial `color`) and 6 built-in agents match.

---

## [2026-04-02 09:11 PM PKT] Claude Code v2.1.90

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Agent | Remove `Bash` from Official Claude Agents table — official docs list 5 built-in agents, `Bash` is not among them | ✅ COMPLETE (removed Bash row, renumbered 6→5 agents) |
| 2 | LOW | Field Docs | Update `color` field description — remove "absent from official frontmatter table" note; `color` now appears in official supported frontmatter fields table | ✅ COMPLETE (removed unofficial note from color field description) |

---

## [2026-04-03 08:30 PM PKT] Claude Code v2.1.91

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Field Docs | Update `permissionMode` field description — add `auto` as a valid value (official docs now list: `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan`) | ✅ COMPLETE (added `auto` between `acceptEdits` and `dontAsk` in permissionMode description) |

---

## [2026-04-04 10:43 PM PKT] Claude Code v2.1.92

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-08 09:34 PM PKT] Claude Code v2.1.96

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Field Docs | Update `model` field description — add full model ID support (e.g., `claude-opus-4-6`) alongside aliases | ✅ COMPLETE (updated description to match official docs wording) |
| 2 | LOW | Field Docs | Update `effort` field description — add `max (Opus 4.6 only)` qualifier | ✅ COMPLETE (added Opus 4.6 only note to max option) |
| 3 | LOW | Field Docs | Update `color` field description — replace `(e.g., green, magenta)` with explicit valid values: `red`, `blue`, `green`, `yellow`, `purple`, `orange`, `pink`, `cyan` | ✅ COMPLETE (replaced example-based description with exhaustive valid values list) |

---

## [2026-04-09 11:34 PM PKT] Claude Code v2.1.97

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-11 06:10 PM PKT] Claude Code v2.1.101

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-13 08:02 PM PKT] Claude Code v2.1.101

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-14 11:14 PM PKT] Claude Code v2.1.107

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-16 08:16 PM PKT] Claude Code v2.1.110

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-18 07:53 PM PKT] Claude Code v2.1.114

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-24 12:27 AM PKT] Claude Code v2.1.118

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-26 01:10 PM PKT] Claude Code v2.1.119

No drift detected — report is fully in sync with official docs. All 16 frontmatter fields and 5 built-in agents match.

---

## [2026-04-29 12:49 AM PKT] Claude Code v2.1.121

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match. One out-of-scope enum-value update was applied at the user's request.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Field Docs | Update `effort` field description — add `xhigh` between `high` and `max` to match official docs' enum value list | ✅ COMPLETE (inserted `xhigh` on line 33; mirrors the v2.1.91 pattern when `auto` was added to `permissionMode`) |

---

## [2026-05-01 03:30 PM PKT] Claude Code v2.1.126

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-05-12 11:38 PM PKT] Claude Code v2.1.139

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-05-21 12:05 AM PKT] Claude Code v2.1.145

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-05-25 04:26 PM PKT] Claude Code v2.1.150

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-01 12:02 AM PKT] Claude Code v2.1.158

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-01 11:38 AM PKT] Claude Code v2.1.159

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-02 11:37 AM PKT] Claude Code v2.1.160

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-03 11:37 AM PKT] Claude Code v2.1.161

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-04 11:37 AM PKT] Claude Code v2.1.162

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-05 11:37 AM PKT] Claude Code v2.1.165

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-06 11:38 AM PKT] Claude Code v2.1.167

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-07 11:34 AM PKT] Claude Code v2.1.168

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-08 11:34 AM PKT] Claude Code v2.1.168

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-09 11:34 AM PKT] Claude Code v2.1.169

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-10 11:35 AM PKT] Claude Code v2.1.170

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-11 11:34 AM PKT] Claude Code v2.1.173

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-12 11:34 AM PKT] Claude Code v2.1.175

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-13 11:34 AM PKT] Claude Code v2.1.176

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-14 11:35 AM PKT] Claude Code v2.1.176

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-15 11:35 AM PKT] Claude Code v2.1.176

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-16 11:35 AM PKT] Claude Code v2.1.178

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-17 11:35 AM PKT] Claude Code v2.1.179

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-18 11:35 AM PKT] Claude Code v2.1.181

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

---

## [2026-06-19 11:35 AM PKT] Claude Code v2.1.183

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item:** `prompt` appears in the `--agents` CLI JSON field enumeration in the official docs (alongside `description`, `tools`, `color`, etc.) but is absent from the dedicated "Supported frontmatter fields" table. Since our report tracks file-based frontmatter, this is not a drift finding — but if the docs promote `prompt` to the main frontmatter table, the report will need updating.

---

## [2026-06-20 11:34 AM PKT] Claude Code v2.1.183

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-21 11:35 AM PKT] Claude Code v2.1.185

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-22 11:34 AM PKT] Claude Code v2.1.185

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-23 11:35 AM PKT] Claude Code v2.1.186

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-24 11:34 AM PKT] Claude Code v2.1.187

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-25 11:34 AM PKT] Claude Code v2.1.191

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-26 11:35 AM PKT] Claude Code v2.1.193

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-27 11:34 AM PKT] Claude Code v2.1.195

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-28 11:35 AM PKT] Claude Code v2.1.195

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

---

## [2026-06-30 11:35 AM PKT] Claude Code v2.1.196

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs now reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. This is a wording/value difference within the field description, not a field addition or removal — out of scope for tracked dimensions.

---

## [2026-06-29 11:35 AM PKT] Claude Code v2.1.195

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (new):** Official docs now reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. This is a wording/value difference within the field description, not a field addition or removal — out of scope for tracked dimensions, but worth updating.

---

## [2026-07-01 11:35 AM PKT] Claude Code v2.1.197

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-02 11:37 AM PKT] Claude Code v2.1.198

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-03 11:37 AM PKT] Claude Code v2.1.199

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-04 11:37 AM PKT] Claude Code v2.1.201

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-05 11:37 AM PKT] Claude Code v2.1.201

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-06 11:37 AM PKT] Claude Code v2.1.201

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-07 11:37 AM PKT] Claude Code v2.1.202

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-08 11:37 AM PKT] Claude Code v2.1.204

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-09 11:37 AM PKT] Claude Code v2.1.205

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-10 11:37 AM PKT] Claude Code v2.1.206

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-11 11:36 AM PKT] Claude Code v2.1.207

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-12 03:30 PM PKT] Claude Code v2.1.207

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-13 11:37 AM PKT] Claude Code v2.1.207

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-14 11:37 AM PKT] Claude Code v2.1.208

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-15 11:37 AM PKT] Claude Code v2.1.210

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-16 11:37 AM PKT] Claude Code v2.1.211

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-17 11:37 AM PKT] Claude Code v2.1.212

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-18 11:37 AM PKT] Claude Code v2.1.214

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-19 11:37 AM PKT] Claude Code v2.1.215

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-20 11:37 AM PKT] Claude Code v2.1.215

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-21 11:37 AM PKT] Claude Code v2.1.216

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-22 11:38 AM PKT] Claude Code v2.1.217

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-23 11:37 AM PKT] Claude Code v2.1.218

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-24 11:36 AM PKT] Claude Code v2.1.218

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-4-8` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-25 11:39 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-26 11:39 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

---

## [2026-07-27 11:39 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (new):** Official docs describe `Explore`'s model as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. This is a value change within an existing row, not an add/remove — out of scope for tracked dimensions, but worth updating.

---

## [2026-07-28 11:38 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

---

## [2026-07-29 11:37 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

---

## [2026-07-30 11:41 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

---

## [2026-07-31 11:37 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

---

## [2026-08-01 11:37 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

---

## [2026-08-02 11:37 AM PKT] Claude Code v2.1.220

No drift detected on the two tracked dimensions — all 16 frontmatter fields and 5 built-in agents match.

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

---

## [2026-08-07 11:38 AM PKT] Claude Code v2.1.224

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval to add claude agent row to official agents table) |

---

## [2026-08-08 11:37 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-09 11:39 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-10 11:46 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-11 11:38 AM PKT] Claude Code v2.1.227

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-12 11:38 AM PKT] Claude Code v2.1.228

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-13 11:38 AM PKT] Claude Code v2.1.229

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-14 11:48 AM PKT] Claude Code v2.1.232

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-15 11:38 AM PKT] Claude Code v2.1.233

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-16 11:38 AM PKT] Claude Code v2.1.233

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-17 11:45 AM PKT] Claude Code v2.1.233

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; requested via Agent tool or `/subtask`; cannot spawn further forks (model: inherits, tools: same as main session) | NEW |

---

## [2026-08-18 11:37 AM PKT] Claude Code v2.1.234

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; requested via Agent tool or `/subtask`; cannot spawn further forks (model: inherits, tools: same as main session) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-17) |

---

## [2026-08-19 11:38 AM PKT] Claude Code v2.1.235

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; requested via Agent tool or `/subtask`; cannot spawn further forks (model: inherits, tools: same as main session) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-17) |

---

## [2026-08-20 11:37 AM PKT] Claude Code v2.1.237

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Remove `fork` from tracking — official docs (6 agents: Explore, Plan, general-purpose, claude, statusline-setup, claude-code-guide) do not list `fork`; previous flagging was a false positive | ❌ INVALID (fork not found in official docs as of this scan; prior ON HOLD entries were incorrect) |

---

## [2026-08-21 11:37 AM PKT] Claude Code v2.1.238

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-22 11:37 AM PKT] Claude Code v2.1.239

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-23 11:38 AM PKT] Claude Code v2.1.241

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-24 11:37 AM PKT] Claude Code v2.1.241

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; enabled by default in interactive sessions; requested via Agent tool or `/subtask` (model: same as main session, tools: same as main session) | ✋ ON HOLD (NEW — previously INVALID on 2026-08-20 when not found in docs; now confirmed in official docs as of v2.1.241; official docs list 7 agents total) |

---

## [2026-08-25 11:38 AM PKT] Claude Code v2.1.245

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; requested via Agent tool or `/subtask`; cannot spawn further forks (model: same as main session, tools: same as main session) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-24) |

---

## [2026-08-26 11:40 AM PKT] Claude Code v2.1.246

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; requested via Agent tool or `/subtask`; cannot spawn further forks (model: same as main session, tools: same as main session) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-24) |

---

## [2026-08-27 11:37 AM PKT] Claude Code v2.1.247

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 2 | HIGH | New Agent | `fork` agent absent from official docs in current scan — docs now list 6 agents (Explore, Plan, general-purpose, claude, statusline-setup, claude-code-guide); previous recurring finding based on doc state that listed 7 agents | ❌ INVALID (fork not found in official docs as of v2.1.247 scan; prior ON HOLD entries reflect doc state that has since changed) |

---

## [2026-08-28 11:37 AM PKT] Claude Code v2.1.250

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-29 11:39 AM PKT] Claude Code v2.1.251

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only) | ✋ ON HOLD (awaiting user approval — NEW) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-08-30 11:37 AM PKT] Claude Code v2.1.251

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 3 | HIGH | New Agent | Add `fork` to Official Claude Agents table — inherits full parent conversation, system prompt, model, and message history; requested via Agent tool or `/subtask`; cannot spawn further forks (model: same as main session, tools: same as main session) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-17; docs inconsistently list/omit this agent across recent versions) |

---

## [2026-09-01 11:38 AM PKT] Claude Code v2.1.252

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-02 11:37 AM PKT] Claude Code v2.1.258

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-03 11:37 AM PKT] Claude Code v2.1.259

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-04 11:39 AM PKT] Claude Code v2.1.260

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-08-31 11:41 AM PKT] Claude Code v2.1.251

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (new):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report lists `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan` — `manual` is absent. This is a value addition within an existing field description, not a field add/remove — out of scope for tracked dimensions, but worth noting.

---

## [2026-09-07 11:37 AM PKT] Claude Code v2.1.263

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-05 11:37 AM PKT] Claude Code v2.1.261

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-08 11:38 AM PKT] Claude Code v2.1.263

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-09 11:42 AM PKT] Claude Code v2.1.266

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-10 11:36 AM PKT] Claude Code v2.1.267

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-11 11:36 AM PKT] Claude Code v2.1.268

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-12 11:38 AM PKT] Claude Code v2.1.269

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-14 11:37 AM PKT] Claude Code v2.1.270

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-13 11:37 AM PKT] Claude Code v2.1.270

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 2 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-16 11:36 AM PKT] Claude Code v2.1.273

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-15 11:38 AM PKT] Claude Code v2.1.272

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — NEW) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`, requires v2.1.200+). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-17 11:36 AM PKT] Claude Code v2.1.274

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-18 11:42 AM PKT] Claude Code v2.1.276

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-20 11:37 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-21 11:36 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-19 11:36 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-22 11:37 AM PKT] Claude Code v2.1.278

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-23 11:45 AM PKT] Claude Code v2.1.280

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-25 11:45 AM PKT] Claude Code v2.1.282

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-24 11:45 AM PKT] Claude Code v2.1.281

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-27 11:45 AM PKT] Claude Code v2.1.283

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-09-26 11:45 AM PKT] Claude Code v2.1.283

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-28 11:45 AM PKT] Claude Code v2.1.283

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-29 11:45 AM PKT] Claude Code v2.1.284

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-09-30 11:45 AM PKT] Claude Code v2.1.285

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-10-01 11:45 AM PKT] Claude Code v2.1.286

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-10-02 11:45 AM PKT] Claude Code v2.1.287

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

**Watch item (recurring):** `prompt` remains in the `--agents` CLI JSON field enumeration in the official docs but is absent from the "Supported frontmatter fields" table. Still not a drift finding for file-based frontmatter tracking.

**Watch item (recurring):** Official docs reference `fable` as a model alias and `claude-opus-5-5` as the example full model ID; the report's `model` field description still shows `claude-opus-4-6` and omits `fable`. Out of scope for tracked dimensions.

**Watch item (recurring):** `Explore`'s model is described in official docs as inheriting from the main conversation (capped at Opus on the Claude API); the report's built-in agents table lists it as `haiku`. Value change within an existing row — out of scope for tracked dimensions, but worth updating.

**Watch item (recurring):** Official docs now list `manual` as a valid `permissionMode` value (alias for `default`). Our report's `permissionMode` description omits `manual`. Value addition within an existing field description — out of scope for tracked dimensions.

---

## [2026-10-03 11:45 AM PKT] Claude Code v2.1.288

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-04 11:45 AM PKT] Claude Code v2.1.289

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-05 11:46 AM PKT] Claude Code v2.1.289

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-11 11:45 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-12 11:45 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 4 | LOW | New Field | Watch: `autoCompactWindow` added in v2.1.296 changelog (lets a subagent auto-compact earlier than the main conversation's window) — not yet in official docs frontmatter table; will become a HIGH drift item when docs catch up | ✋ ON HOLD (not yet in official docs — NEW) |

---

## [2026-10-13 11:45 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 4 | LOW | New Field | Watch: `autoCompactWindow` added in v2.1.296 changelog (lets a subagent auto-compact earlier than the main conversation's window) — not yet in official docs frontmatter table; will become a HIGH drift item when docs catch up | ✋ ON HOLD (not yet in official docs — RECURRING since 2026-10-12) |

---

## [2026-10-14 11:45 AM PKT] Claude Code v2.1.299

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 2 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 3 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 4 | LOW | New Field | Watch: `autoCompactWindow` added in v2.1.296 changelog (lets a subagent auto-compact earlier than the main conversation's window) — not yet in official docs frontmatter table; will become a HIGH drift item when docs catch up | ✋ ON HOLD (not yet in official docs — RECURRING since 2026-10-12) |

---

## [2026-10-15 11:45 AM PKT] Claude Code v2.1.300

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — auto-compact window from 100000 to 1000000 tokens; agent compacts when context reaches this count rather than the main conversation's limit; requires v2.1.296+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12 as LOW watch; upgraded to HIGH now confirmed in official docs) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-17 11:45 AM PKT] Claude Code v2.1.302

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — auto-compact window from 100000 to 1000000 tokens; agent compacts when context reaches this count rather than the main conversation's limit; requires v2.1.296+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-15) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-18 11:33 AM PKT] Claude Code v2.1.302

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — auto-compact window from 100000 to 1000000 tokens; agent compacts when context reaches this count rather than the main conversation's limit; requires v2.1.296+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-19 11:33 AM PKT] Claude Code v2.1.303

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; requires v2.1.296+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — Set to `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load. Ignored when agent runs as main session via `--agent` or `agent` setting. Introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; `cacheTtl` key set to `5m` or `1h` for prompt cache lifetime; reads from subagent files only; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all agent used when no specialized agent fits; also the default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-20 11:33 AM PKT] Claude Code v2.1.304

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-21 11:33 AM PKT] Claude Code v2.1.306

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-22 11:33 AM PKT] Claude Code v2.1.308

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-23 11:33 AM PKT] Claude Code v2.1.309

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-24 11:33 AM PKT] Claude Code v2.1.310

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-25 11:33 AM PKT] Claude Code v2.1.310

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-26 11:33 AM PKT] Claude Code v2.1.310

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-27 11:33 AM PKT] Claude Code v2.1.311

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-28 11:34 AM PKT] Claude Code v2.1.312

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-29 11:33 AM PKT] Claude Code v2.1.312

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-30 11:34 AM PKT] Claude Code v2.1.314

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-10-31 11:33 AM PKT] Claude Code v2.1.316

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-01 11:32 AM PKT] Claude Code v2.1.316

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-02 11:33 AM PKT] Claude Code v2.1.316

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-03 11:34 AM PKT] Claude Code v2.1.317

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-04 11:33 AM PKT] Claude Code v2.1.318

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-05 11:33 AM PKT] Claude Code v2.1.318

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-06 11:43 AM PKT] Claude Code v2.1.318

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-07 11:33 AM PKT] Claude Code v2.1.319

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-08 11:32 AM PKT] Claude Code v2.1.319

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-09 11:33 AM PKT] Claude Code v2.1.319

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-10 11:33 AM PKT] Claude Code v2.1.322

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-11 11:33 AM PKT] Claude Code v2.1.322

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-12 11:33 AM PKT] Claude Code v2.1.322

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-13 11:33 AM PKT] Claude Code v2.1.323

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-14 11:33 AM PKT] Claude Code v2.1.325

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-15 11:33 AM PKT] Claude Code v2.1.325

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-16 11:33 AM PKT] Claude Code v2.1.325

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-17 11:32 AM PKT] Claude Code v2.1.326

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-18 11:33 AM PKT] Claude Code v2.1.327

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-19 11:33 AM PKT] Claude Code v2.1.328

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-20 11:32 AM PKT] Claude Code v2.1.329

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-21 11:33 AM PKT] Claude Code v2.1.330

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |

---

## [2026-11-22 11:32 AM PKT] Claude Code v2.1.330

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — NEW) |

---

## [2026-11-23 11:33 AM PKT] Claude Code v2.1.330

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-11-24 11:33 AM PKT] Claude Code v2.1.331

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-11-25 11:33 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-11-27 11:33 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-11-28 11:33 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-11-29 11:33 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-11-30 11:33 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-01 11:33 AM PKT] Claude Code v2.1.333

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-02 11:33 AM PKT] Claude Code v2.1.334

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-03 11:33 AM PKT] Claude Code v2.1.335

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-04 11:32 AM PKT] Claude Code v2.1.336

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-05 11:32 AM PKT] Claude Code v2.1.337

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-06 11:32 AM PKT] Claude Code v2.1.337

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-07 11:32 AM PKT] Claude Code v2.1.337

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-08 11:32 AM PKT] Claude Code v2.1.339

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-09 11:32 AM PKT] Claude Code v2.1.340

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-10 11:32 AM PKT] Claude Code v2.1.341

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-11 11:33 AM PKT] Claude Code v2.1.345

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-12 11:32 AM PKT] Claude Code v2.1.346

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-13 11:32 AM PKT] Claude Code v2.1.346

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-14 11:33 AM PKT] Claude Code v2.1.346

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-15 11:32 AM PKT] Claude Code v2.1.347

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-16 11:32 AM PKT] Claude Code v2.1.348

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent; default for dispatched background sessions (model: inherits, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-18 11:33 AM PKT] Claude Code v2.1.352

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count from 100000 to 1000000; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-19 11:31 AM PKT] Claude Code v2.1.353

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-20 11:32 AM PKT] Claude Code v2.1.353

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-21 11:31 AM PKT] Claude Code v2.1.353

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-22 11:31 AM PKT] Claude Code v2.1.355

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-23 11:31 AM PKT] Claude Code v2.1.357

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-24 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-25 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-26 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-27 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-28 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-29 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-30 11:32 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2026-12-31 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2027-01-01 11:32 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |

---

## [2027-01-02 11:31 AM PKT] Claude Code v2.1.358

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `autoCompactWindow` to Frontmatter Fields table (integer, optional — lowers this subagent's auto-compact window to a token count of 100000 or more; added in v2.1.296; confirmed in official docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-10-12) |
| 2 | HIGH | New Field | Add `omitClaudeMd` to Frontmatter Fields table (boolean, optional — set `true` to launch without user, project, and local CLAUDE.md files; managed policy files still load; introduced in v2.1.271) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-09-15) |
| 3 | HIGH | New Field | Add `experimental` to Frontmatter Fields table (object, optional — experimental options; currently `cacheTtl` key set to `5m` or `1h` for per-agent prompt cache TTL; requires v2.1.248+) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-29) |
| 4 | HIGH | New Agent | Add `claude` to Official Claude Agents table — catch-all for tasks that don't fit a specialized agent (model: follows subagent model order, tools: all) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-08-07) |
| 5 | HIGH | New Agent | Add `web-fetch` to Official Claude Agents table — used when Claude reads a web page in a session using this subagent (model: Haiku or session's model when Haiku unavailable; tools: not listed in docs) | ✋ ON HOLD (awaiting user approval — RECURRING since 2026-11-22) |
