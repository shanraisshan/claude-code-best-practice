# Skills Report Changelog

**Status Legend:**

| Status | Meaning |
|--------|---------|
| ✅ `COMPLETE (reason)` | Action was taken and resolved successfully |
| ❌ `INVALID (reason)` | Finding was incorrect, not applicable, or intentional |
| ✋ `ON HOLD (reason)` | Action deferred — waiting on external dependency or user decision |

---

## [2026-03-13 04:22 PM PKT] Claude Code v2.1.74

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Extra Bundled Skill | `keybindings-help` is in local report but absent from official docs bundled skills list — investigate whether to remove or keep | ✅ COMPLETE (removed from bundled skills table — it is a local custom skill in this repo, not an official bundled skill; `/keybindings` is a built-in CLI command) |

---

## [2026-03-15 12:49 PM PKT] Claude Code v2.1.76

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Field Accuracy | `name` field Required column reads "Recommended" in local report but official docs now list it as "No" (optional) — update to match | ✅ COMPLETE (updated `name` Required from "Recommended" to "No" to match official docs) |

---

## [2026-03-17 12:42 PM PKT] Claude Code v2.1.77

No drift detected — frontmatter fields (10) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-18 11:38 PM PKT] Claude Code v2.1.78

No drift detected — frontmatter fields (10) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-19 11:54 AM PKT] Claude Code v2.1.79

No drift detected — frontmatter fields (10) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-20 08:32 AM PKT] Claude Code v2.1.80

No drift detected — frontmatter fields (10) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-21 09:07 PM PKT] Claude Code v2.1.81

No drift detected — frontmatter fields (11) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-23 09:48 PM PKT] Claude Code v2.1.81

No drift detected — frontmatter fields (11) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-25 08:06 PM PKT] Claude Code v2.1.83

No drift detected — frontmatter fields (11) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-26 12:59 PM PKT] Claude Code v2.1.84

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `shell` field to frontmatter table — accepts `bash` (default) or `powershell`, controls shell for `!command` blocks in skill content | ✅ COMPLETE (added to frontmatter table, count updated 11→12) |

---

## [2026-03-27 06:25 PM PKT] Claude Code v2.1.85

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `paths` field to frontmatter table — accepts glob patterns (string or YAML list) that limit when a skill auto-activates | ✅ COMPLETE (added to frontmatter table, count updated 12→13) |

---

## [2026-03-28 05:59 PM PKT] Claude Code v2.1.86

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-03-31 06:51 PM PKT] Claude Code v2.1.88

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-01 12:27 PM PKT] Claude Code v2.1.89

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-02 09:11 PM PKT] Claude Code v2.1.90

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-03 08:28 PM PKT] Claude Code v2.1.91

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-04 10:38 PM PKT] Claude Code v2.1.92

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-08 09:33 PM PKT] Claude Code v2.1.96

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-09 11:30 PM PKT] Claude Code v2.1.97

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-11 06:08 PM PKT] Claude Code v2.1.101

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-13 08:02 PM PKT] Claude Code v2.1.101

No drift detected — frontmatter fields (13) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-14 11:13 PM PKT] Claude Code v2.1.107

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `when_to_use` field to frontmatter table — additional context for when Claude should invoke the skill; appended to `description` in skill listing, counts toward 1,536-char cap | ✅ COMPLETE (added to frontmatter table after `description`, count updated 13→14) |

---

## [2026-04-16 08:17 PM PKT] Claude Code v2.1.110

No drift detected — frontmatter fields (14) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-18 07:53 PM PKT] Claude Code v2.1.114

No drift detected — frontmatter fields (14) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-24 12:27 AM PKT] Claude Code v2.1.118

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `arguments` field to frontmatter table — accepts string or YAML list; named positional arguments for `$name` substitution in skill content; maps to argument positions in order | ✅ COMPLETE (added `arguments` row after `argument-hint`, count updated 14→15) |

---

## [2026-04-26 01:09 PM PKT] Claude Code v2.1.119

No drift detected — frontmatter fields (15) and bundled skills (5) are fully synchronized with official docs.

---

## [2026-04-29 12:48 AM PKT] Claude Code v2.1.121

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `fewer-permission-prompts` to official bundled skills table — introduced in v2.1.112; canonical commands reference (`/en/commands`) marks it `[Skill]` alongside the other 5 bundled skills. The Skills Reference prose at `/en/skills` undercounts (lists 5); commands page is authoritative | ✅ COMPLETE (added row 6 to bundled skills table, count updated 5→6) |

---

## [2026-05-01 03:30 PM PKT] Claude Code v2.1.126

No drift detected — frontmatter fields (15) and bundled skills (6) are fully synchronized with official docs.

---

## [2026-05-12 11:36 PM PKT] Claude Code v2.1.139

No drift detected — frontmatter fields (15) and bundled skills (6) are fully synchronized with official docs.

---

## [2026-05-21 12:04 AM PKT] Claude Code v2.1.145

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `run` to official bundled skills table — launch and drive the project's app to see a change working (requires v2.1.145) | ✅ COMPLETE (added as row 7, count updated 6→9) |
| 2 | HIGH | New Skill | Add `verify` to official bundled skills table — build and run the app to confirm a change works without falling back to tests/type checks (requires v2.1.145) | ✅ COMPLETE (added as row 8, count updated 6→9) |
| 3 | HIGH | New Skill | Add `run-skill-generator` to official bundled skills table — teaches `/run` and `/verify` how to build/launch the project, records a per-project recipe at `.claude/skills/run-<name>/` (requires v2.1.145) | ✅ COMPLETE (added as row 9, count updated 6→9) |

---

## [2026-05-25 04:25 PM PKT] Claude Code v2.1.150

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Renamed Skill | Rename `simplify` (row 1) to `code-review`; update description — `/simplify` was renamed to `/code-review` in v2.1.147, now reviews the current diff for correctness bugs at a chosen effort level (`--comment` posts findings as inline PR comments) | ✅ COMPLETE (renamed row 1 to `code-review` and rewrote description; bundled skill count stays 9) |
| 2 | LOW | Skill Naming | Agent flagged `fewer-permission-prompts` (report row 6) vs changelog name `less-permission-prompts` (v2.1.111) — verify which is canonical | ❌ INVALID (live `/` skill menu in this session confirms `fewer-permission-prompts` is the shipping name; report row 6 is correct, no change) |

---

## [2026-06-01 12:01 AM PKT] Claude Code v2.1.158

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `disallowed-tools` to frontmatter table — tools removed from Claude's available pool while the skill is active (accepts space/comma-separated string or YAML list; clears on next message). Introduced v2.1.152, reaffirmed v2.1.157. Update count 15→16 | ✅ COMPLETE (added `disallowed-tools` row after `allowed-tools`, count updated 15→16) |
| 2 | HIGH | New Skill | Add `simplify` to official bundled skills table — cleanup-only review (reuse, simplification, efficiency, abstraction level), four review agents in parallel; from v2.1.154 it does NOT hunt for correctness bugs (use `/code-review` for that). Update count 9→10 | ✅ COMPLETE (added as row 10, count updated 9→10) |

---

## [2026-06-01 10:11 AM PKT] Claude Code v2.1.159

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-02 10:03 AM PKT] Claude Code v2.1.160

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-03 10:03 AM PKT] Claude Code v2.1.161

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-04 10:03 AM PKT] Claude Code v2.1.162

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-05 10:03 AM PKT] Claude Code v2.1.163

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-06 10:08 AM PKT] Claude Code v2.1.167

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-07 10:04 AM PKT] Claude Code v2.1.168

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-08 10:04 AM PKT] Claude Code v2.1.168

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-09 10:04 AM PKT] Claude Code v2.1.169

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-10 10:04 AM PKT] Claude Code v2.1.170

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-11 10:08 AM PKT] Claude Code v2.1.172

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-12 10:07 AM PKT] Claude Code v2.1.175

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-13 10:07 AM PKT] Claude Code v2.1.176

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-14 10:07 AM PKT] Claude Code v2.1.176

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-15 10:08 AM PKT] Claude Code v2.1.176

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-16 10:08 AM PKT] Claude Code v2.1.178

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-17 10:07 AM PKT] Claude Code v2.1.179

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-18 10:05 AM PKT] Claude Code v2.1.181

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-19 10:06 AM PKT] Claude Code v2.1.183

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-20 10:06 AM PKT] Claude Code v2.1.183

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-21 10:06 AM PKT] Claude Code v2.1.185

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-22 10:06 AM PKT] Claude Code v2.1.185

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-23 10:06 AM PKT] Claude Code v2.1.186

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-24 10:06 AM PKT] Claude Code v2.1.187

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-25 10:06 AM PKT] Claude Code v2.1.191

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-26 10:06 AM PKT] Claude Code v2.1.193

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-27 10:06 AM PKT] Claude Code v2.1.195

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-28 10:06 AM PKT] Claude Code v2.1.195

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-29 10:07 AM PKT] Claude Code v2.1.195

No drift detected — frontmatter fields (16) and bundled skills (10) are fully synchronized with official docs.

---

## [2026-06-30 10:07 AM PKT] Claude Code v2.1.196

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `design-sync` to official bundled skills table — converts React design system and uploads to Claude Design; supports optional name argument (e.g., `/design-sync Acme DS`); first-time sync verifies all components (can take hours on large repos); available on Anthropic API only (unavailable on Bedrock, Google Cloud Agent Platform, Microsoft Foundry). Count updated 10→11 | ✅ COMPLETE (added as row 11, count updated 10→11) |

---

## [2026-07-01 10:05 AM PKT] Claude Code v2.1.197

No drift detected — frontmatter fields (16) and bundled skills (11) are fully synchronized with official docs.

---

## [2026-07-02 10:03 AM PKT] Claude Code v2.1.198

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `dataviz` to official bundled skills table — design charts, graphs, and dashboards with a color-palette validator for accessible, consistent visualizations; introduced in v2.1.187. Count updated 11→12 | ✅ COMPLETE (added as row 12, count updated 11→12) |

---

## [2026-07-03 10:03 AM PKT] Claude Code v2.1.199

No drift detected — frontmatter fields (16) and bundled skills (12) are fully synchronized with official docs.

---

## [2026-07-04 10:03 AM PKT] Claude Code v2.1.201

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Factual Correction | Fix `dataviz` introduced version in bundled skills table — report says v2.1.187 but official changelog and commands reference both say v2.1.198 | ✅ COMPLETE (corrected introduced version v2.1.187 → v2.1.198 in row 12 of bundled skills table) |

---

## [2026-07-05 10:03 AM PKT] Claude Code v2.1.201

No drift detected — frontmatter fields (16) and bundled skills (12) are fully synchronized with official docs.

---

## [2026-07-06 10:04 AM PKT] Claude Code v2.1.201

No drift detected — frontmatter fields (16) and bundled skills (12) are fully synchronized with official docs.

---

## [2026-07-08 10:02 AM PKT] Claude Code v2.1.204

No drift detected — frontmatter fields (16) and bundled skills (12) are fully synchronized with official docs.

---

## [2026-07-09 10:03 AM PKT] Claude Code v2.1.205

No drift detected — frontmatter fields (16) and bundled skills (12) are fully synchronized with official docs.

---

## [2026-07-10 10:02 AM PKT] Claude Code v2.1.206

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `doctor` to official bundled skills table — reclassified from built-in command to bundled skill in v2.1.205; the one bundled skill exempt from `disableBundledSkills`, stays typable even when that setting is on. Count updated 12→13 | ✅ COMPLETE (added as row 13, count updated 12→13) |

---

## [2026-07-11 10:02 AM PKT] Claude Code v2.1.207

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-12 10:03 AM PKT] Claude Code v2.1.207

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-13 10:03 AM PKT] Claude Code v2.1.207

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-14 10:03 AM PKT] Claude Code v2.1.208

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-15 10:03 AM PKT] Claude Code v2.1.210

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-16 10:03 AM PKT] Claude Code v2.1.211

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-17 10:03 AM PKT] Claude Code v2.1.212

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-18 10:04 AM PKT] Claude Code v2.1.214

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-19 10:03 AM PKT] Claude Code v2.1.215

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-20 10:04 AM PKT] Claude Code v2.1.215

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-21 10:03 AM PKT] Claude Code v2.1.216

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-22 10:03 AM PKT] Claude Code v2.1.217

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-23 10:03 AM PKT] Claude Code v2.1.218

No drift detected — frontmatter fields (16) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-24 10:04 AM PKT] Claude Code v2.1.218

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `background` field to frontmatter table — only applies with `context: fork`; set to `false` to wait for the forked subagent's result in the current turn instead of running in the background (default: `true`). Count updated 16→17 | ✅ COMPLETE (added `background` after `agent` in frontmatter table, count updated 16→17) |
| 2 | MED | New Skill | Investigate `deep-research` as a potential bundled skill — changelog v2.1.216 changed its invocation to manual-only, but official docs also use it as a user-authored skill example, making bundled status ambiguous | ✋ ON HOLD (naming ambiguity: docs use `deep-research` as both a bundled invocation example and a user-authored skill example; needs human review to confirm bundled status before adding) |
| 3 | LOW | New Skill | Investigate `ultrareview` as a potential bundled skill — changelog v2.1.218 mentions fixing `/ultrareview` with descriptive arguments, suggesting it may be a bundled max-effort code-review variant | ✋ ON HOLD (low confidence: changelog mention is insufficient to confirm bundled status; needs human review) |

---

## [2026-07-25 10:06 AM PKT] Claude Code v2.1.220

No new drift detected — frontmatter fields (17) and bundled skills (13) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Resolved ON HOLD | `deep-research` (held 2026-07-24): confirmed `/deep-research` is tagged Workflow in the commands reference, not a bundled skill | ❌ INVALID (commands reference marks it as Workflow — correctly absent from bundled skills table) |
| 2 | LOW | Resolved ON HOLD | `ultrareview` (held 2026-07-24): confirmed not a bundled skill — absent from commands reference bundled skills list | ❌ INVALID (absent from official commands reference; changelog mention was insufficient to confirm bundled status) |

---

## [2026-07-26 10:04 AM PKT] Claude Code v2.1.220

No drift detected — frontmatter fields (17) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-27 10:07 AM PKT] Claude Code v2.1.220

No drift detected — frontmatter fields (17) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-28 10:09 AM PKT] Claude Code v2.1.220

No drift detected — frontmatter fields (17) and bundled skills (13) are fully synchronized with official docs.

---

## [2026-07-29 10:06 AM PKT] Claude Code v2.1.220

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `review` to official bundled skills table — fast single-pass, read-only review of a GitHub pull request; became Skill-tool-invocable in v2.1.108; from v2.1.186–v2.1.201 used the `/code-review medium` engine; v2.1.202 reverted to fast single-pass. Count updated 13→15 | ✅ COMPLETE (added as row 14, count updated 13→15) |
| 2 | HIGH | New Skill | Add `security-review` to official bundled skills table — review the current diff for security vulnerabilities and suggest fixes; supports `--fix` and `--comment` flags; became Skill-tool-invocable in v2.1.108. Count updated 13→15 | ✅ COMPLETE (added as row 15, count updated 13→15) |

---

## [2026-07-30 10:08 AM PKT] Claude Code v2.1.220

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential Removed Skill | `review` (row 14) and `security-review` (row 15) are in local report but lack the `**[Skill]**` marker in the official commands reference — investigate whether this is a docs omission or a product removal | ✋ ON HOLD (likely a docs omission — both skills remain live and Skill-tool-invocable in the current session; awaiting human review before removing) |

---

## [2026-07-31 10:08 AM PKT] Claude Code v2.1.220

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential Removed Skills | `review` (row 14) and `security-review` (row 15) classification confirmed by today's research: official docs explicitly distinguish bundled skills (13 total) from "built-in commands reachable via the Skill tool" (`/init`, `/review`, `/security-review`) — report's bundled count of 15 overstates by 2; `/init` is also Skill-tool-invocable per docs but absent from report | ✋ ON HOLD (recurring from 2026-07-30; now confirmed as classification drift, not a docs omission; awaiting human review before reclassifying rows or moving them to a separate Skill-tool-invocable built-ins section) |

---

## [2026-08-01 10:06 AM PKT] Claude Code v2.1.220

No new drift detected — frontmatter fields (17) and bundled skills (15) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Resolved ON HOLD | `review` and `security-review` classification (held since 2026-07-30): official commands reference now confirms both are labeled **Skill** with 15 total bundled skills — report count of 15 is correct | ❌ INVALID (commands reference confirms both as bundled skills; report count of 15 is correct and no reclassification needed) |

---

## [2026-08-02 10:05 AM PKT] Claude Code v2.1.220

No new frontmatter drift detected — frontmatter fields (17) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential Removed Skills | `review` (row 14) and `security-review` (row 15) are not marked `**[Skill]**` in the official commands reference — raw marker count yields 13 bundled skills; official skills docs describe these two as built-in commands reachable via the Skill tool, not bundled skills. Count should be 13, not 15 | ✋ ON HOLD (recurring from 2026-07-30; 2026-08-01 run marked INVALID based on commands reference, but today's raw marker count re-confirms 13 bundled skills; awaiting human review before removing rows 14–15 or updating count) |

---

## [2026-08-07 10:08 AM PKT] Claude Code v2.1.224

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Field | Add `metadata` to frontmatter table — free-form YAML map for own key-value data read by external tooling from `SKILL.md`; Claude Code accepts but does not act on it; part of the Agent Skills spec. Count updated 17→20 | ✅ COMPLETE (added to frontmatter table after `shell`, count updated 17→20) |
| 2 | HIGH | New Field | Add `license` to frontmatter table — license covering the skill; part of Agent Skills spec; Claude Code accepts but does not act on it. Count updated 17→20 | ✅ COMPLETE (added to frontmatter table after `metadata`, count updated 17→20) |
| 3 | HIGH | New Field | Add `compatibility` to frontmatter table — environment requirements for the skill (max 500 chars), intended products or system prerequisites; part of Agent Skills spec; Claude Code accepts but does not act on it. Count updated 17→20 | ✅ COMPLETE (added to frontmatter table after `license`, count updated 17→20) |
| 4 | HIGH | Removed Skill | `review` (row 14) confirmed changed to alias of `/code-review` in v2.1.223 — no longer a distinct bundled skill; changelog v2.1.223: "Changed `/review` to be an alias of `/code-review`"; remove row 14 from bundled skills table | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 5 | MED | Potential Removed Skill | `security-review` (row 15) not marked `**[Skill]**` in official commands reference — official docs list 13 bundled skills; may be a docs omission since skill remains Skill-tool-invocable in live session | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |

---

## [2026-08-08 10:06 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — collapsed into `/code-review` alias in v2.1.223; commands reference no longer marks it **[Skill]**; report description describes pre-v2.1.223 behavior and is now stale | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) not marked **[Skill]** in commands reference — official docs list 13 bundled skills; skill remains Skill-tool-invocable per CHANGELOG but structural bundled-skill classification requires human review | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-09 10:09 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference shows no **[Skill]** marker; local description still describes pre-v2.1.223 standalone behavior | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — docs classify as built-in command reachable via Skill tool, not a bundled skill; official docs list 13 bundled skills (excludes both `review` and `security-review`); commands reference shows no **[Skill]** marker | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-10 10:09 AM PKT] Claude Code v2.1.226

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate `/review` row; local description still describes pre-v2.1.223 standalone fast-single-pass behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |

---

## [2026-08-11 10:06 AM PKT] Claude Code v2.1.227

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker; local description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills total; no changelog corroboration of removal in last 10 versions; may be a docs-side classification issue rather than a product removal | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-12 10:10 AM PKT] Claude Code v2.1.228

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — official docs classify it as a "built-in command reachable via the Skill tool" (same category as `/init`), not a bundled skill; commands reference lists 13 [Skill]-marked rows, neither `review` nor `security-review` among them | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-13 10:07 AM PKT] Claude Code v2.1.229

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Resolved ON HOLD | `security-review` (row 15) ON HOLD from 2026-07-30: two independent research agents confirm commands reference lists `security-review` as one of 14 official bundled skills | ❌ INVALID (confirmed bundled — both agents independently count security-review in the 14 official bundled skills; recurring ambiguity resolved; row 15 is correct, no action needed) |

---

## [2026-08-14 10:06 AM PKT] Claude Code v2.1.232

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — commands reference does not mark it **[Skill]**; official docs classify 13 bundled skills; today's research agent again confirms absence of **[Skill]** marker despite 2026-08-13 run marking INVALID | ✋ ON HOLD (recurring from 2026-07-30; classification remains ambiguous across runs; awaiting human review before removing) |

---

## [2026-08-15 10:05 AM PKT] Claude Code v2.1.233

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs classify 13 bundled skills; no changelog corroboration of removal in last 10 versions; classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-16 10:06 AM PKT] Claude Code v2.1.233

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior; changelog v2.1.233 explicitly calls it a "bundled skill alias". Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills (excludes `review` and `security-review`); no changelog corroboration of removal in last 10 versions (2.1.223–2.1.233); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-17 10:06 AM PKT] Claude Code v2.1.233

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills; agent also notes description drift (row 15 mentions `--fix`/`--comment` flags but official docs row no longer does); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or updating description) |

---

## [2026-08-18 10:09 AM PKT] Claude Code v2.1.234

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; v2.1.233 changelog explicitly mentions fixing "bundled skill aliases (`/checkup`, `/review`) reporting Unknown command", confirming alias-only status; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — official skills docs now explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", definitively classifying it as a built-in command reachable via Skill tool, not a bundled skill; this is the strongest doc-level evidence yet for reclassification | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or moving to a separate built-in-commands-via-Skill section) |

---

## [2026-08-19 10:05 AM PKT] Claude Code v2.1.235

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; docs `/review` row carries no [Skill] marker and is documented as "Alias of `/code-review`"; changelog v2.1.233 confirms alias-only status by fixing "bundled skill aliases like `/checkup` and `/review` reporting Unknown command". Row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills; no changelog corroboration of removal in last 10 versions (v2.1.225–v2.1.235); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-20 10:05 AM PKT] Claude Code v2.1.237

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.228–v2.1.237); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-21 10:05 AM PKT] Claude Code v2.1.238

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior; official docs list 13 bundled skills. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.229–v2.1.238); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-22 10:05 AM PKT] Claude Code v2.1.239

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; official skills page explicitly calls `/review` "the bundled alias" of `code-review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.230–v2.1.239); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-23 10:04 AM PKT] Claude Code v2.1.241

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; commands reference explicitly documents: "Alias of `/code-review`… Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request by number"; row 14 description still describes pre-v2.1.223 standalone behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.232–v2.1.241); classification remains ambiguous across runs | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-24 10:12 AM PKT] Claude Code v2.1.241

No new drift detected — frontmatter fields (20) and bundled skills (15) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; official skills docs explicitly state `/review` was "a separate command" before v2.1.223, confirming alias-only status; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.232–v2.1.241) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-08-25 10:08 AM PKT] Claude Code v2.1.241

No new drift detected — frontmatter fields (20) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no `[Skill]` marker for `/review`; docs classify it as "Alias of `/code-review`"; changelog v2.1.233 groups it as a "bundled skill alias" (not a distinct bundled skill); row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 13 bundled skills. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no `[Skill]` marker; official docs list 13 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in v2.1.232–v2.1.241 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |

---

## [2026-08-26 10:27 AM PKT] Claude Code v2.1.246

No new drift detected — frontmatter fields (20) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; docs explicitly state "Before v2.1.223, `/review` was a separate command"; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 13 bundled skills. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a bundled skill; commands reference carries no [Skill] marker; official docs list 13 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in v2.1.235–v2.1.246 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |

---

## [2026-08-27 10:05 AM PKT] Claude Code v2.1.247

No new drift detected — frontmatter fields (20) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; docs note "a `code-review` skill in `.claude/skills/` replaces the bundled `/code-review`, and the alias `/review` never runs your skill"; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 13 bundled skills. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 13 bundled skills (excludes both `review` and `security-review`); skill remains Skill-tool-invocable in live session; no changelog corroboration of removal in v2.1.236–v2.1.247 | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-28 10:08 AM PKT] Claude Code v2.1.250

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Potential New Skill | `workflow-authoring` added in v2.1.248 — ships with Claude Code but carries no `**[Skill]**` marker in the commands reference and is not user-invocable; loaded as internal reference material only | ❌ INVALID (no [Skill] marker in commands reference; not a bundled skill per official criteria — correctly absent from bundled skills table) |
| 2 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 13 bundled skills. Count should update 15→14 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 15) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.240–v2.1.250) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-29 10:02 AM PKT] Claude Code v2.1.251

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `workflow-authoring` to official bundled skills table — loads the reference for writing dynamic workflow scripts (script API, resume behavior, quality patterns, worked examples); available only when dynamic workflows are enabled; confirmed `[Skill]`-marked in commands reference as of v2.1.251; introduced v2.1.248. Count updated 15→16 | ✅ COMPLETE (added as row 16, count updated 15→16) |
| 2 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference has no separate [Skill] marker for `/review`; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count would update 16→15 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 15) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.241–v2.1.251) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-30 10:06 AM PKT] Claude Code v2.1.251

No new drift detected — frontmatter fields (20) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs explicitly document it as "Alias of `/code-review`"; changelog v2.1.223 announced the change; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 14 bundled skills. Count should update 16→15 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — commands reference carries no [Skill] marker; official skills docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; official docs list 14 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.241–v2.1.251) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-08-31 10:08 AM PKT] Claude Code v2.1.251

No new drift detected — frontmatter fields (20) are fully synchronized with official docs.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "typing the bundled alias `/review` never runs your skill"; changelog v2.1.223 announced "Changed `/review` to be an alias of `/code-review`"; row 14 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 14 bundled skills. Count should update 16→15 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 15) — not marked [Skill] in commands reference; official docs list 14 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.239–v2.1.251) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-09-01 10:03 AM PKT] Claude Code v2.1.252

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `design` to official bundled skills table — draft UI mockups, screen flows, landing pages, or posters as artboards on one canvas, published as an artifact running a research preview of Claude Design's editor; where saving is enabled artboards are edited on the canvas; otherwise view-and-export as PNG or PDF; requires a session where artifacts are available; available on Anthropic API only (unavailable on Bedrock, Google Cloud Agent Platform, Microsoft Foundry). Introduced v2.1.234. Count updated 16→17 | ✅ COMPLETE (added as row 11, design-sync shifted to row 12, remaining rows renumbered; count updated 16→17) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15, renumbered from 14) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs explicitly state "typing the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 15 bundled skills. Count should update 17→16 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16, renumbered from 15) — not marked [Skill] in commands reference; official skills docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.242–v2.1.252) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing) |

---

## [2026-09-02 10:04 AM PKT] Claude Code v2.1.258

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 17 vs 15 in official docs — difference accounted for by two recurring ON HOLD removals below.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; official skills docs state "typing the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 15 bundled skills. Count should update 17→16 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.243–v2.1.258) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-03 10:05 AM PKT] Claude Code v2.1.259

Frontmatter fields (20) fully synchronized with official docs. Added 2 missing bundled skills (`design`, `workflow-authoring`) confirmed in official docs; 2 recurring ON HOLD removal items remain.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `design` to official bundled skills table — draft UI mockups, screen flows, landing pages, or posters as artboards on one canvas, published as an artifact running a research preview of Claude Design's editor; where saving is enabled artboards are edited on the canvas; otherwise view-and-export as PNG or PDF; requires a session where artifacts are available; available on Anthropic API only (unavailable on Bedrock, Google Cloud Agent Platform, Microsoft Foundry). Introduced v2.1.234. Count updated 15→17 | ✅ COMPLETE (added as row 11, design-sync shifted to row 12, remaining rows renumbered; count updated 15→17) |
| 2 | HIGH | New Skill | Add `workflow-authoring` to official bundled skills table — load the reference for writing dynamic workflow scripts: script API, resume behavior, quality patterns, and worked examples; Claude normally loads it on its own before writing a script; available only when dynamic workflows are enabled; introduced v2.1.248. Count updated 15→17 | ✅ COMPLETE (added as row 17, count updated 15→17) |
| 3 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs explicitly state "typing the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 15 bundled skills. Count should update 17→16 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 4 | MED | Potential Removed Skill | `security-review` (row 16) — official skills docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.249–v2.1.259) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-04 10:05 AM PKT] Claude Code v2.1.260

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 17 vs 15 in official docs — difference accounted for by two recurring ON HOLD removals below.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs commands table states "Alias of `/code-review`… Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request by number"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 15 bundled skills. Count should update 17→16 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs list 15 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.246–v2.1.260); may be a docs-side omission rather than a product removal | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-05 10:05 AM PKT] Claude Code v2.1.261

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 17 vs 15 in official docs — difference accounted for by two recurring ON HOLD removals below. Note: `/skill-doctor` added in v2.1.261 is a built-in command (untagged in commands reference), not a bundled skill — correctly absent from the table.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "Alias of `/code-review`… Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 15 bundled skills. Count should update 17→16 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not tagged [Skill] in commands reference; official docs classify it as a "built-in command reachable through the Skill tool" (same category as `/init`), not a distinct bundled skill; official docs list 15 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.247–v2.1.261) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-06 10:05 AM PKT] Claude Code v2.1.263

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 17 vs 15 in official docs — difference accounted for by two recurring ON HOLD removals below. No new bundled skills or frontmatter fields in v2.1.262–v2.1.263.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; commands reference row explicitly reads "Alias of `/code-review`… takes the same effort levels and flags"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 15 bundled skills. Count should update 17→16 | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; official docs list 15 bundled skills (excludes both `review` and `security-review`); no changelog corroboration of removal in last 10 versions (v2.1.254–v2.1.263); still appears in live session skill listings | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-07 10:05 AM PKT] Claude Code v2.1.263

New bundled skill detected: `skill-doctor` (v2.1.261) — added to bundled skills table. Frontmatter fields (20) remain fully synchronized. Note: today's research agent confirms `skill-doctor` carries the [Skill] marker in the commands reference, superseding the 2026-09-05 run's INVALID classification. Two recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `skill-doctor` to official bundled skills table — reports which loaded skills go unused and what each costs in context, so you can prune them; confirmed [Skill]-tagged in commands reference; introduced v2.1.261. Count updated 17→18 | ✅ COMPLETE (added as row 18, count updated 17→18) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; commands reference row reads "Alias of `/code-review`… takes the same effort levels and flags"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Official docs list 18 bundled skills. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.254–v2.1.263); still appears in live session skill listings | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-08 10:05 AM PKT] Claude Code v2.1.263

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 18; official docs confirmed 15 (3 unverifiable due to commands-reference page truncation — `simplify`, `review`, `security-review` fell in truncated sections; absence from truncated fetch is not evidence of removal). No new bundled skills or frontmatter fields in v2.1.263.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request by number"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.247–v2.1.263); still appears in live session skill listings | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-09 10:08 AM PKT] Claude Code v2.1.266

No drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. Latest version v2.1.266 (versions v2.1.264–v2.1.266 contain no new bundled skills or frontmatter fields).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request by number"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.257–v2.1.266); still appears in live session skill listings | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-10 10:03 AM PKT] Claude Code v2.1.267

No drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.267 (changelog shows only an `effort:` frontmatter bug fix on an already-documented field).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request by number"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.258–v2.1.267); still appears in live session skill listings | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-11 10:03 AM PKT] Claude Code v2.1.268

No drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.268.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs list it as "Review code changes (alias: `/review`)" under `code-review`, confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.259–v2.1.268); still appears in live session skill listings | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-12 10:02 AM PKT] Claude Code v2.1.269

No drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.269 (changelog shows only `claude plugin eval`, `/output-style` command, `/focus` spinner tip, and terminal/session/permission fixes — none skills-related).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; official docs now explicitly state "the bundled alias `/review` never runs your skill" and list a single bundled row: `/code-review — Code review skill (has /review alias)`; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.260–v2.1.269) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-13 10:04 AM PKT] Claude Code v2.1.270

No drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new frontmatter fields or bundled skills in v2.1.259–v2.1.270; `skill-doctor` (v2.1.261) is already in row 18.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.261–v2.1.270) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-14 10:03 AM PKT] Claude Code v2.1.270

No drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new frontmatter fields or bundled skills in v2.1.261–v2.1.270; changelog entries in this window contain only bug fixes and non-skills-related changes.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.261–v2.1.270) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |

---

## [2026-09-15 10:01 AM PKT] Claude Code v2.1.272

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 18 vs 15 confirmed in official commands reference — 2 recurring ON HOLD removals continue, plus 1 new potential removal flagged for `skill-doctor`.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "Before v2.1.223, `/review` was a separate command that ran a single-pass, read-only review of a GitHub pull request by number"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs classify it as a built-in command reachable via the Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.263–v2.1.272) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked [Skill] in commands reference as of today; official docs say "Requires Claude Code v2.1.252 or later and feature-flag fetching" (contradicts CHANGELOG v2.1.261 add date); no changelog corroboration of removal in last 10 versions (v2.1.263–v2.1.272); may be a docs-side omission rather than a product removal | ✋ ON HOLD (NEW finding; autonomous run cannot remove without human review; contradicts 2026-09-07 confirmation — requires human review before removing or reclassifying) |

---

## [2026-09-16 10:05 AM PKT] Claude Code v2.1.273

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 18 vs 15 confirmed in official commands reference — 3 recurring ON HOLD removals continue; no new additive changes detected.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs explicitly state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.264–v2.1.273) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list 15 bundled skills (excludes `review`, `security-review`, and `skill-doctor`); no changelog corroboration of removal in last 10 versions (v2.1.264–v2.1.273); may be a docs-side omission rather than a product removal | ✋ ON HOLD (recurring from 2026-09-15; autonomous run cannot remove without human review) |

---

## [2026-09-17 10:02 AM PKT] Claude Code v2.1.274

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 18; official commands reference confirms 17 [Skill]-marked skills (difference accounted for by 1 recurring ON HOLD removal: `review`). Today's research agent cross-validated across four fetches and explicitly confirms `security-review` and `skill-doctor` as part of the 17 — both recurring ON HOLD findings resolved as INVALID.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Resolved ON HOLD | `security-review` (row 16) — recurring ON HOLD from 2026-07-30: today's research agent cross-validated across four fetches and explicitly lists `security-review` as one of 17 confirmed [Skill]-marked bundled skills; the "built-in command reachable via Skill tool" classification from previous docs fetches was a docs-side rendering inconsistency | ❌ INVALID (confirmed bundled — `security-review` is in the official 17-skill [Skill]-marked list; row 16 is correct, no action needed) |
| 3 | MED | Resolved ON HOLD | `skill-doctor` (row 18) — ON HOLD from 2026-09-15: today's research agent cross-validated across four fetches and explicitly lists `skill-doctor` as one of 17 confirmed [Skill]-marked bundled skills; the 2026-09-15/16 "not marked [Skill]" findings were docs-side rendering truncation artifacts | ❌ INVALID (confirmed bundled — `skill-doctor` is in the official 17-skill [Skill]-marked list; row 18 is correct, no action needed) |

---

## [2026-09-18 10:06 AM PKT] Claude Code v2.1.276

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 18; today's research agent confirms 15 [Skill]-marked skills in commands reference — 2 recurring ON HOLD removals continue, plus `skill-doctor` re-flagged (contradicts yesterday's INVALID resolution). No new bundled skills in v2.1.274–v2.1.276; skill-syncing from claude.ai accounts (v2.1.275) adds user-installed skills, not bundled ones.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.267–v2.1.276) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — today's research agent counts 15 [Skill]-marked bundled skills excluding `skill-doctor` (contradicting 2026-09-17 run which confirmed it among 17 [Skill]-marked skills); no changelog corroboration of removal in last 10 versions (v2.1.267–v2.1.276); persistent docs-rendering ambiguity across multiple runs | ✋ ON HOLD (re-flagged; contradicts 2026-09-17 INVALID resolution; recurring docs-rendering inconsistency requires human review) |

---

## [2026-09-19 10:02 AM PKT] Claude Code v2.1.278

No new drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.269–v2.1.278 (skill-related changes in this window are behavior/sync/bugfix items only). Three recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 18→17 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — docs-rendering inconsistency: some fetches include it in the [Skill]-marked list (2026-09-17), others do not (2026-09-15/16/18); no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (re-flagged 2026-09-18; recurring docs-rendering inconsistency requires human review) |

---

## [2026-09-20 10:05 AM PKT] Claude Code v2.1.278

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: today's research agent cross-validated the commands reference and explicitly lists `review` as one of 18 [Skill]-marked rows (16 distinct after removing aliases `/checkup`→`/doctor` and `/proactive`→`/loop`); `review` is NOT flagged as alias — resolves the long-running ON HOLD from 2026-07-30. Two ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Resolved ON HOLD | `review` (row 15) — recurring ON HOLD from 2026-07-30: today's research agent explicitly lists `review` among 18 [Skill]-marked rows in commands reference and counts it among 16 distinct bundled skills; only `checkup` and `proactive` identified as aliases; `review` is not flagged as alias in this fetch | ❌ INVALID (today's research confirms `review` is [Skill]-marked and distinct; row 15 is correct, no removal needed; recurring ambiguity resolved) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — not marked [Skill] in commands reference; official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked [Skill] in commands reference; docs classify it as built-in command; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278); persistent docs-rendering ambiguity across multiple runs | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-21 10:03 AM PKT] Claude Code v2.1.278

No new drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.267–v2.1.278. Two recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 2 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering ambiguity persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-22 10:03 AM PKT] Claude Code v2.1.278

No new drift detected — frontmatter fields (20) and bundled skills (18) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.269–v2.1.278. Two recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 2 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering ambiguity persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.269–v2.1.278) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-23 10:12 AM PKT] Claude Code v2.1.280

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `update-config` to official bundled skills table — configure the Claude Code harness via `settings.json`; describe any settings change (allow a command, set an env var, add a hook) and Claude edits the matching settings file; for simple options like theme or model, use `/config` instead. Count updated 18→19 | ✅ COMPLETE (added as row 19, count updated 18→19) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 19→18 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.271–v2.1.280) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — skills page lists it but commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.271–v2.1.280) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-24 10:13 AM PKT] Claude Code v2.1.281

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog mentions "the bundled artifact-design skill now asks Claude for plain, direct prose" but it is absent from the commands reference and appears to be model-invoked only (not user-typeable); needs human review before adding | ✋ ON HOLD (new finding; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 19→18 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.271–v2.1.281) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.271–v2.1.281) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-25 10:13 AM PKT] Claude Code v2.1.282

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 19; official docs confirm 16 [Skill]-marked skills — 4 recurring ON HOLD items continue; no new additive changes in v2.1.272–v2.1.282.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 19→18 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.272–v2.1.282) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.272–v2.1.282) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-26 10:12 AM PKT] Claude Code v2.1.283

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 19; official docs confirm 16 [Skill]-marked skills — 4 recurring ON HOLD items continue; no new additive changes in v2.1.273–v2.1.283. Note: v2.1.283 added `/doctor prompt-audit` subcommand (not a new bundled skill) and reverted the v2.1.282 `claude-ai` name reservation; no bundled skills added or removed.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 19→18 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.273–v2.1.283) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.273–v2.1.283) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-27 10:12 AM PKT] Claude Code v2.1.283

No new drift detected — frontmatter fields (20) and bundled skills (19 in report vs 16 in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.273–v2.1.283. Four recurring ON HOLD items continue; no additive actions to auto-execute.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 19→18 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.273–v2.1.283) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.273–v2.1.283) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-28 10:21 AM PKT] Claude Code v2.1.283

No new drift detected — frontmatter fields (20) and bundled skills (19 in report vs 16 in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.273–v2.1.283. Four recurring ON HOLD items continue; no additive actions to auto-execute.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 19→18 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.273–v2.1.283) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.273–v2.1.283) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-29 10:14 AM PKT] Claude Code v2.1.284

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `slides` to official bundled skills table — make a new presentation as a Claude Slides artifact filled from a brief (e.g., `/slides a quarterly review for the sales team`); confirmed [Skill]-marked in commands reference as of v2.1.284. Count updated 19→20 | ✅ COMPLETE (added as row 20, count updated 19→20) |
| 2 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 3 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 20→19 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 4 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.274–v2.1.284) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.274–v2.1.284) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-01 10:15 AM PKT] Claude Code v2.1.286

No new drift detected — frontmatter fields (20) and bundled skills (20 official) are fully synchronized with official docs. Local report lists 23 bundled skills; 3-row difference accounted for by recurring ON HOLD items. No new bundled skills or frontmatter fields in v2.1.276–v2.1.286.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 23→22 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.276–v2.1.286) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.276–v2.1.286) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-09-30 10:12 AM PKT] Claude Code v2.1.285

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `artifact-capabilities` to official bundled skills table — loads the reference for the runtime capabilities a published artifact can use, such as calling connectors or offering a file download, including which ones your account has; Claude normally loads it on its own before building a page that uses one; available where artifacts are. Count updated 20→23 | ✅ COMPLETE (added as row 21, count updated 20→23) |
| 2 | HIGH | New Skill | Add `artifact-diagramming` to official bundled skills table — loads diagramming guidance for artifacts: when a diagram helps, what to draw, and how to write inline SVG that stays legible in light and dark themes; Claude normally loads it on its own when a diagram would help in an artifact; requires v2.1.221+. Count updated 20→23 | ✅ COMPLETE (added as row 22, count updated 20→23) |
| 3 | HIGH | New Skill | Add `claude-in-chrome` to official bundled skills table — has Claude carry out a task in your browser (test a page, fill a form, read console logs) through Claude in Chrome; available when Chrome integration is enabled (e.g. `claude --chrome`). Count updated 20→23 | ✅ COMPLETE (added as row 23, count updated 20→23) |
| 4 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 5 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 23→22 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 6 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.276–v2.1.285) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 7 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.276–v2.1.285) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-02 10:16 AM PKT] Claude Code v2.1.287

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 23; official docs confirm 20 [Skill]-marked skills — 4 recurring ON HOLD items continue (1 potential addition, 3 potential removals); no new bundled skills or frontmatter fields in v2.1.278–v2.1.287.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 23→22 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.278–v2.1.287) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.278–v2.1.287) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-03 10:12 AM PKT] Claude Code v2.1.288

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. Bundled skills: local report lists 23; official docs confirm 20 [Skill]-marked skills — 4 recurring ON HOLD items continue (1 potential addition, 3 potential removals); no new bundled skills or frontmatter fields in v2.1.278–v2.1.288.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 23→22 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.278–v2.1.288) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.278–v2.1.288) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential New Skill | Add `artifact-design` to bundled skills table — v2.1.281 changelog explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; absent from commands reference and appears model-invoked only (not user-typeable via `/`); requires confirmation before adding | ✋ ON HOLD (recurring from 2026-09-24; artifact-design referenced as bundled in v2.1.281 changelog but absent from commands reference; awaiting human review before adding) |

---

## [2026-10-04 10:12 AM PKT] Claude Code v2.1.289

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `artifact-design` to official bundled skills table — changelog v2.1.281 explicitly states "the bundled artifact-design skill now asks Claude for plain, direct prose"; loads design guidance for artifact pages (layout, theming, sizing, prose style); confirmed present in active session skills list; Claude loads it automatically before building artifacts. Count updated 23→24 | ✅ COMPLETE (added as row 24, count updated 23→24) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 24→23 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.280–v2.1.289) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.280–v2.1.289) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-05 10:16 AM PKT] Claude Code v2.1.289

No new drift detected — frontmatter fields (20) and bundled skills (24) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.280–v2.1.289. Three recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 24→23 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.280–v2.1.289) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.280–v2.1.289) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-13 10:13 AM PKT] Claude Code v2.1.296

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 24 in official docs) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.287–v2.1.296. Three recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.287–v2.1.296) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.287–v2.1.296) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-12 10:19 AM PKT] Claude Code v2.1.296

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `plugin-authoring` to official bundled skills table — make a mod: a change to Claude's own interface or behaviour, such as a live pane or panel, a band above the prompt, a status line, a toast, a slash command, or a hook on tool calls or prompts; used to make, change or debug a mod or its hooks module; confirmed bundled via changelog v2.1.290 and v2.1.295 ("the built-in `plugin-authoring` skill"). Count updated 24→25 | ✅ COMPLETE (added as row 25, count updated 24→25) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.287–v2.1.296) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.287–v2.1.296) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-15 10:11 AM PKT] Claude Code v2.1.300

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs official docs listing 11 explicitly; report count reflects confirmed bundled skills across changelog + commands reference) are synchronized. No new bundled skills or frontmatter fields in v2.1.289–v2.1.300. Three recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.289–v2.1.300) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.289–v2.1.300) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-14 10:13 AM PKT] Claude Code v2.1.299

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs the official docs page listing 12 explicitly; local report count reflects confirmed bundled skills across changelog + commands reference) are synchronized. No new bundled skills or frontmatter fields in v2.1.288–v2.1.299. Three recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.288–v2.1.299) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.288–v2.1.299) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |

---

## [2026-10-17 10:12 AM PKT] Claude Code v2.1.302

No new additive drift detected — frontmatter fields (20) are fully synchronized with official docs. No new bundled skills in v2.1.290–v2.1.302. Three recurring ON HOLD removals continue; one new potential classification issue flagged for `plugin-authoring` (added 2026-10-12 via built-in plugin mechanism, not through the standard bundled skill mechanism).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.290–v2.1.302) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.290–v2.1.302) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a bundled skill per official criteria; changelog calls it "the built-in `plugin-authoring` skill" (v2.1.295, v2.1.300) but this ships via built-in plugin rather than the bundled skill mechanism; no changelog corroboration of removal in last 10 versions (v2.1.290–v2.1.302) | ✋ ON HOLD (NEW finding; ships via built-in plugin rather than as a traditional bundled skill; awaiting human review before removing or reclassifying) |

---

## [2026-10-18 10:03 AM PKT] Claude Code v2.1.302

No new frontmatter drift detected — frontmatter fields (20) are fully synchronized with official docs. No new bundled skills in v2.1.290–v2.1.302. Two description corrections auto-executed: `plugin-authoring` version corrected (v2.1.290 → v2.1.287) and `design-sync` closing notice added. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Factual Correction | Fix `plugin-authoring` (row 25) introduced version — report said "Mentioned since v2.1.290" but official docs state "Requires Claude Code v2.1.287 or later" | ✅ COMPLETE (updated description to "Requires v2.1.287+") |
| 2 | LOW | Description Update | Add `design-sync` (row 12) closing notice — v2.1.302 changelog notes standalone Claude Design closes December 14, 2026 | ✅ COMPLETE (appended closing notice to row 12 description) |
| 3 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 4 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.290–v2.1.302) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not consistently mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.290–v2.1.302) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 6 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a bundled skill per official criteria; no changelog corroboration of removal in last 10 versions (v2.1.290–v2.1.302) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-19 10:04 AM PKT] Claude Code v2.1.303

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. No new bundled skills or frontmatter fields in v2.1.292–v2.1.303. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; docs state "the bundled alias `/review` never runs your skill"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in v2.1.292–v2.1.303 | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; report says "Introduced v2.1.261" but docs say v2.1.252; no changelog corroboration of removal in v2.1.292–v2.1.303 | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog calls it "the built-in `plugin-authoring` skill" (v2.1.300, v2.1.299, v2.1.295); no changelog corroboration of removal in v2.1.292–v2.1.303 | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-21 10:04 AM PKT] Claude Code v2.1.306

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. No new bundled skills in v2.1.295–v2.1.306. Version badge updated v2.1.304 → v2.1.306. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; Skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.295–v2.1.306) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; report says "Introduced v2.1.261" but docs say v2.1.252; no changelog corroboration of removal in last 10 versions (v2.1.295–v2.1.306) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog calls it "the built-in `plugin-authoring` skill" (v2.1.304, v2.1.300, v2.1.299); no changelog corroboration of removal in last 10 versions (v2.1.295–v2.1.306) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-20 10:04 AM PKT] Claude Code v2.1.304

No new drift detected — frontmatter fields (20) are fully synchronized with official docs. No new bundled skills in v2.1.294–v2.1.304. Version badge updated v2.1.303 → v2.1.304. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; commands reference carries no separate [Skill] marker for `/review`; Skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.294–v2.1.304) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; report says "Introduced v2.1.261" but docs say v2.1.252; no changelog corroboration of removal in last 10 versions (v2.1.294–v2.1.304) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog calls it "the built-in `plugin-authoring` skill" (v2.1.304, v2.1.300, v2.1.299); no changelog corroboration of removal in last 10 versions (v2.1.294–v2.1.304) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-22 10:04 AM PKT] Claude Code v2.1.308

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | LOW | Type Correction | Fix `allowed-tools` type in frontmatter table — official docs list it as "string or list" but report had "string"; corrected to "string/list" | ✅ COMPLETE (auto-executed: updated `allowed-tools` type from "string" to "string/list" to match official docs) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; official skills page explicitly states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.299–v2.1.308) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — docs-rendering inconsistency persists: skills page omits bundled classification; no changelog corroboration of removal in last 10 versions (v2.1.299–v2.1.308) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog calls it "the built-in `plugin-authoring` skill" (v2.1.300, v2.1.304); no changelog corroboration of removal in last 10 versions (v2.1.299–v2.1.308) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-23 10:04 AM PKT] Claude Code v2.1.309

No new drift detected — frontmatter fields (20) and bundled skills (25) are fully synchronized with official docs in v2.1.300–v2.1.309. Version badge updated v2.1.308 → v2.1.309. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.300–v2.1.309) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — docs-rendering inconsistency persists: skills page omits bundled classification; report says "Introduced v2.1.261" but docs say v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.300–v2.1.309) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.309, v2.1.304, v2.1.300 | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-25 10:04 AM PKT] Claude Code v2.1.310

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.301–v2.1.310. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — docs-rendering inconsistency persists: skills page omits bundled classification; report says "Introduced v2.1.261" but docs say v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.309, v2.1.304, v2.1.300; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-24 10:04 AM PKT] Claude Code v2.1.310

No new drift detected — frontmatter fields (20) and bundled skills (25) are fully synchronized with official docs in v2.1.301–v2.1.310. Version badge updated v2.1.309 → v2.1.310. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — docs-rendering inconsistency persists: skills page omits bundled classification; report says "Introduced v2.1.261" but docs say v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.309, v2.1.304, v2.1.300; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-26 10:04 AM PKT] Claude Code v2.1.310

No new drift detected — frontmatter fields (20) and bundled skills (25) are fully synchronized with official docs in v2.1.301–v2.1.310. Version badge updated Oct 25 → Oct 26. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — docs-rendering inconsistency persists: skills page omits bundled classification; report says "Introduced v2.1.261" but docs say v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.309, v2.1.304, v2.1.300; no changelog corroboration of removal in last 10 versions (v2.1.301–v2.1.310) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-27 10:04 AM PKT] Claude Code v2.1.311

No new drift detected — frontmatter fields (20) and bundled skills (25) are fully synchronized with official docs in v2.1.302–v2.1.311. No new bundled skills or frontmatter fields in this range. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.302–v2.1.311) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.302–v2.1.311) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.309, v2.1.304, v2.1.300; no changelog corroboration of removal in last 10 versions (v2.1.302–v2.1.311) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-28 10:03 AM PKT] Claude Code v2.1.312

No new drift detected — frontmatter fields (20) and bundled skills (25) are fully synchronized with official docs in v2.1.303–v2.1.312. No new bundled skills or frontmatter fields in this range. Version badge updated v2.1.311 → v2.1.312. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.303–v2.1.312) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.303–v2.1.312) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.312, v2.1.309, v2.1.304; no changelog corroboration of removal in last 10 versions (v2.1.303–v2.1.312) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-29 10:04 AM PKT] Claude Code v2.1.312

No drift detected — frontmatter fields (20) and bundled skills (25) are fully synchronized with official docs in v2.1.302–v2.1.312. No new bundled skills or frontmatter fields in this range. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.302–v2.1.312) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.302–v2.1.312) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.312, v2.1.309, v2.1.304; no changelog corroboration of removal in last 10 versions (v2.1.302–v2.1.312) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-30 10:05 AM PKT] Claude Code v2.1.314

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.304–v2.1.314. Version badge updated v2.1.312 → v2.1.314. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; v2.1.314 changelog calls it "a prompt-based command"; no changelog corroboration of removal in last 10 versions (v2.1.304–v2.1.314) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.304–v2.1.314) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.314, v2.1.312, v2.1.309; no changelog corroboration of removal in last 10 versions (v2.1.304–v2.1.314) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-10-31 10:03 AM PKT] Claude Code v2.1.316

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.305–v2.1.316. Version badge updated v2.1.314 → v2.1.316. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.316) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.316) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.316, v2.1.314, v2.1.312; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.316) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-01 10:04 AM PKT] Claude Code v2.1.316

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.303–v2.1.316. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.303–v2.1.316) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.303–v2.1.316) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.316, v2.1.314, v2.1.312; no changelog corroboration of removal in last 10 versions (v2.1.303–v2.1.316) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-02 10:03 AM PKT] Claude Code v2.1.316

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.305–v2.1.316. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.316) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.316) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.316, v2.1.314, v2.1.312; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.316) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-03 10:04 AM PKT] Claude Code v2.1.317

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.306–v2.1.317. Version badge updated v2.1.316 → v2.1.317. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.306–v2.1.317) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.306–v2.1.317) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.317, v2.1.316, v2.1.314; no changelog corroboration of removal in last 10 versions (v2.1.306–v2.1.317) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-04 10:03 AM PKT] Claude Code v2.1.318

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.307–v2.1.318. Version badge updated v2.1.317 → v2.1.318. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.307–v2.1.318) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.307–v2.1.318) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.318, v2.1.317, v2.1.316; no changelog corroboration of removal in last 10 versions (v2.1.307–v2.1.318) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-06 10:04 AM PKT] Claude Code v2.1.318

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.305–v2.1.318. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.318) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.318) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.318, v2.1.317, v2.1.316; no changelog corroboration of removal in last 10 versions (v2.1.305–v2.1.318) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-07 10:03 AM PKT] Claude Code v2.1.319

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.308–v2.1.319. Version badge updated v2.1.318 → v2.1.319. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.318, v2.1.317, v2.1.316; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-08 10:03 AM PKT] Claude Code v2.1.319

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.308–v2.1.319. Version badge updated Nov 07 → Nov 08. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.319, v2.1.318, v2.1.317; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-09 10:04 AM PKT] Claude Code v2.1.319

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.308–v2.1.319. Version badge updated Nov 08 → Nov 09. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.319, v2.1.318, v2.1.317; no changelog corroboration of removal in last 10 versions (v2.1.308–v2.1.319) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-10 10:04 AM PKT] Claude Code v2.1.322

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.309–v2.1.322. Version badge updated v2.1.319 → v2.1.322. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.309–v2.1.322) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.309–v2.1.322) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.322, v2.1.319, v2.1.318; no changelog corroboration of removal in last 10 versions (v2.1.309–v2.1.322) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-11 10:04 AM PKT] Claude Code v2.1.322

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.310–v2.1.322. Version badge date updated Nov 10 → Nov 11. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.310–v2.1.322) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.310–v2.1.322) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.322, v2.1.319, v2.1.318; no changelog corroboration of removal in last 10 versions (v2.1.310–v2.1.322) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-12 10:03 AM PKT] Claude Code v2.1.322

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.313–v2.1.322. Version badge date updated Nov 11 → Nov 12. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; v2.1.233 refers to "bundled skill aliases like `/checkup` and `/review`"; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.313–v2.1.322) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.313–v2.1.322) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.322, v2.1.319, v2.1.318; no changelog corroboration of removal in last 10 versions (v2.1.313–v2.1.322) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-13 10:04 AM PKT] Claude Code v2.1.323

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.314–v2.1.323. Version badge updated v2.1.322 → v2.1.323. Four recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.323) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.323) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.323) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |

---

## [2026-11-14 10:04 AM PKT] Claude Code v2.1.325

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.314–v2.1.325. Version badge updated v2.1.323 → v2.1.325. Four recurring ON HOLD removals continue; `artifact-design` classification discrepancy newly flagged.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`", not a traditional bundled skill; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (new finding; `artifact-design` absent from commands reference [Skill] list but confirmed bundled in changelog; model-invoked only; awaiting human review before removing or reclassifying) |

---

## [2026-11-15 10:03 AM PKT] Claude Code v2.1.325

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.314–v2.1.325.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs classify it as built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; docs list it as built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.319–v2.1.323; no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.314–v2.1.325) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-16 10:03 AM PKT] Claude Code v2.1.325

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.316–v2.1.325. Version badge date updated Nov 15 → Nov 16. Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.325) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.325) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.325) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.325) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-17 10:04 AM PKT] Claude Code v2.1.326

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.316–v2.1.326. Version badge updated v2.1.325 → v2.1.326. Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.326) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.326) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.326) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.326) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-18 10:04 AM PKT] Claude Code v2.1.327

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.316–v2.1.327. Version badge updated v2.1.326 → v2.1.327. Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.327) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.327) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.325, v2.1.323, v2.1.322; no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.327) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.316–v2.1.327) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-19 10:04 AM PKT] Claude Code v2.1.328

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 20 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.317–v2.1.328. Version badge updated v2.1.327 → v2.1.328. Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.317–v2.1.328) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.317–v2.1.328) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.325, v2.1.323, v2.1.322; no changelog corroboration of removal in last 10 versions (v2.1.317–v2.1.328) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.317–v2.1.328) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-20 10:03 AM PKT] Claude Code v2.1.329

No new drift detected — frontmatter fields (20) and bundled skills (25 in report vs 11 explicitly named in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.318–v2.1.329. Version badge updated v2.1.328 → v2.1.329. Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.318–v2.1.329) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.318–v2.1.329) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.325, v2.1.323, v2.1.322; no changelog corroboration of removal in last 10 versions (v2.1.318–v2.1.329) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.318–v2.1.329) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-21 10:02 AM PKT] Claude Code v2.1.330

No new drift detected — frontmatter fields (20) and bundled skills (25) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.319–v2.1.330. Version badge updated v2.1.329 → v2.1.330. Note: v2.1.330 changed how `model` behaves for non-fork skills (a behaviour change, not a new field). Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-22 10:04 AM PKT] Claude Code v2.1.330

No new drift detected — frontmatter fields (20) and bundled skills (25) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.319–v2.1.330. Version badge date updated Nov 21 → Nov 22. Five recurring ON HOLD removals continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |

---

## [2026-11-23 10:02 AM PKT] Claude Code v2.1.330

No new drift detected — frontmatter fields (20) and bundled skills (25) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.319–v2.1.330. Version badge date updated Nov 22 → Nov 23. Five recurring ON HOLD removals continue. Three new description corrections flagged for human review.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 25→24 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.319–v2.1.330) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (new finding; autonomous run defers description edits to human review) |
| 7 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 (the bundled alias `/review` never runs a project `code-review` skill; plain `review` entries in `skillOverrides` do not reach the bundled `/code-review`) | ✋ ON HOLD (new finding; autonomous run defers description edits to human review) |
| 8 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (new finding; autonomous run defers description edits to human review) |

---

## [2026-11-24 10:04 AM PKT] Claude Code v2.1.331

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `ship` to official bundled skills table — commit, push, and open a GitHub pull request; then reviews the change and watches the PR, pushing fixes for review feedback and failing checks; `/ship stop` ends the watch. Count updated 25→27 | ✅ COMPLETE (added as row 26, count updated 25→27) |
| 2 | HIGH | New Skill | Add `steward` to official bundled skills table — watch an open GitHub pull request and push fixes for review feedback and failing checks, without the initial review that `/ship` runs first; `/steward stop` ends the watch; alias `/ship:steward`. Count updated 25→27 | ✅ COMPLETE (added as row 27, count updated 25→27) |
| 3 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 27→26 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 4 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.331) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.331) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 6 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.323, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.331) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 7 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.331) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 8 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |

---

## [2026-11-25 10:03 AM PKT] Claude Code v2.1.332

No new drift detected — frontmatter fields (20) and bundled skills (27) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.321–v2.1.332. Version badge updated v2.1.331 → v2.1.332. Note: v2.1.332 added `computer-use` as a reserved skill name (not a bundled skill). Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 27→26 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.332) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.332) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; changelog confirms "the built-in `plugin-authoring` skill" in v2.1.325, v2.1.322, v2.1.319; no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.332) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only (not user-typeable via `/`); no changelog corroboration of removal in last 10 versions (v2.1.321–v2.1.332) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 8 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-11-27 10:03 AM PKT] Claude Code v2.1.332

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Skill | Add `claude-approvals` to official bundled skills table — Edit, explain, or tune a Claude Approvals policy file or classifier; `/claude-approvals [what to change or explain]`. Requires v2.1.331+. Count updated 27→30 | ✅ COMPLETE (added as row 28, count updated 27→30) |
| 2 | HIGH | New Skill | Add `motion` to official bundled skills table — Make a new animation from your brief as a Claude Motion artifact; available on Desktop/cloud only; requires Team or Enterprise account with Motion template. Requires v2.1.323+. Count updated 27→30 | ✅ COMPLETE (added as row 29, count updated 27→30) |
| 3 | HIGH | New Skill | Add `whiteboard` to official bundled skills table — Make a new whiteboard from your brief as a Claude Whiteboards artifact; requires Whiteboards template enabled. Requires v2.1.323+. Count updated 27→30 | ✅ COMPLETE (added as row 30, count updated 27→30) |
| 4 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 5 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 6 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 7 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 8 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 9 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 12 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-11-28 10:04 AM PKT] Claude Code v2.1.332

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.322–v2.1.332. Version badge date updated Nov 27 → Nov 28. Nine recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 8 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-11-29 10:04 AM PKT] Claude Code v2.1.332

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.322–v2.1.332. Version badge date updated Nov 28 → Nov 29. Nine recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 8 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-11-30 10:03 AM PKT] Claude Code v2.1.332

No new drift detected — frontmatter fields (20) and bundled skills (30) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.322–v2.1.332. Version badge date updated Nov 29 → Nov 30. One new potential finding: `computer-use` as a possible bundled skill (ON HOLD). Nine recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.322–v2.1.332) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (new finding 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-01 10:04 AM PKT] Claude Code v2.1.333

No new drift detected — frontmatter fields (20) and bundled skills (30) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.323–v2.1.333. Version badge updated v2.1.332 → v2.1.333. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.323–v2.1.333) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.323–v2.1.333) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.323–v2.1.333) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.323–v2.1.333) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-02 10:04 AM PKT] Claude Code v2.1.334

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.324–v2.1.334. Version badge updated v2.1.333 → v2.1.334. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.324–v2.1.334) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.324–v2.1.334) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.324–v2.1.334) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.324–v2.1.334) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-03 10:04 AM PKT] Claude Code v2.1.335

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.325–v2.1.335. Version badge updated v2.1.334 → v2.1.335. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.325–v2.1.335) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.325–v2.1.335) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.325–v2.1.335) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.325–v2.1.335) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-04 10:03 AM PKT] Claude Code v2.1.336

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.327–v2.1.336. Version badge updated v2.1.335 → v2.1.336. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.327–v2.1.336) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.327–v2.1.336) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.327–v2.1.336) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.327–v2.1.336) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-05 10:03 AM PKT] Claude Code v2.1.337

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 26 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.328–v2.1.337. Version badge updated v2.1.336 → v2.1.337. Note: v2.1.337 added "Run in background" for running skills (`background: false` keeps it in conversation) — behaviour change only, not a new frontmatter field. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-06 10:03 AM PKT] Claude Code v2.1.337

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.328–v2.1.337. Version badge date updated Dec 05 → Dec 06. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-07 10:03 AM PKT] Claude Code v2.1.337

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.328–v2.1.337. Version badge date updated Dec 06 → Dec 07. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.328–v2.1.337) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-09 10:03 AM PKT] Claude Code v2.1.340

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.330–v2.1.340. Version badge updated v2.1.339 → v2.1.340, Last Updated date updated Dec 08 → Dec 09. Notable v2.1.340 change: skills/commands/agents with frontmatter over 64 KB will not load (load-limit guard, not a new field). Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.330–v2.1.340) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.330–v2.1.340) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.330–v2.1.340) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.330–v2.1.340) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-08 10:03 AM PKT] Claude Code v2.1.339

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.338–v2.1.339. Version badge updated v2.1.337 → v2.1.339, Last Updated date updated Dec 07 → Dec 08. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.329–v2.1.339) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.329–v2.1.339) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.329–v2.1.339) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.329–v2.1.339) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-10 10:03 AM PKT] Claude Code v2.1.341

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 25 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.331–v2.1.341. Version badge updated v2.1.340 → v2.1.341, Last Updated date updated Dec 09 → Dec 10. Notable v2.1.341 change: fixed skills from claude.ai account not syncing when DISABLE_TELEMETRY or DO_NOT_TRACK is set. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.331–v2.1.341) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.331–v2.1.341) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.331–v2.1.341) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.331–v2.1.341) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-11 10:02 AM PKT] Claude Code v2.1.345

No new drift detected — frontmatter fields (20) and bundled skills (30 in report vs 14 named on Skills page, full reference on Commands page) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.332–v2.1.345. Version badge updated v2.1.341 → v2.1.345, Last Updated date updated Dec 10 → Dec 11. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 30→29 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.332–v2.1.345) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.332–v2.1.345) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.332–v2.1.345) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.332–v2.1.345) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-12 10:03 AM PKT] Claude Code v2.1.346

New drift found: `eval-builder` added as row 31 (count 30→31). `review` removal and 9 other items remain ON HOLD from previous runs. Version badge updated v2.1.345 → v2.1.346.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | New Bundled Skill | Add `eval-builder` to official skills table — test `/code-review` on past bugs and tune `REVIEW.md`, or test a Claude Approvals custom classifier; requires subscription sign-in and v2.1.346+ | ✅ COMPLETE (added as row 31; count updated 30→31) |
| 2 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled"; row 15 description still describes standalone fast-single-pass PR review behavior. Count should update 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 3 | MED | Potential Removed Skill | `security-review` (row 16) — official docs classify it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.337–v2.1.346) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; no changelog corroboration of removal in last 10 versions (v2.1.337–v2.1.346) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin"; no changelog corroboration of removal in last 10 versions (v2.1.337–v2.1.346) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 6 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.337–v2.1.346) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 7 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on"; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-13 10:03 AM PKT] Claude Code v2.1.346

No new drift detected — frontmatter fields (20) and bundled skills (31 in report vs 26 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.334–v2.1.346. Version badge remains v2.1.346, Last Updated date updated Dec 12 → Dec 13. Eleven recurring ON HOLD items continue (10 from Dec 12 carry forward unchanged).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.346) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.346) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.346) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.346) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-14 10:03 AM PKT] Claude Code v2.1.346

No new drift detected — frontmatter fields (20) and bundled skills (31 in report vs 14 named on Skills page, full reference on Commands page) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.333–v2.1.346. Version badge remains v2.1.346, Last Updated date updated Dec 13 → Dec 14. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.333–v2.1.346) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.333–v2.1.346) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.333–v2.1.346) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.333–v2.1.346) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-15 10:03 AM PKT] Claude Code v2.1.347

No new drift detected — frontmatter fields (20) and bundled skills (31 in report vs 26 tagged [Skill] in official docs) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.334–v2.1.347. Version badge updated v2.1.346 → v2.1.347, Last Updated date updated Dec 14 → Dec 15. Ten recurring ON HOLD items continue. Notable v2.1.334–v2.1.347 changes (behaviour only, no new fields): v2.1.339 added 64 KB frontmatter load-limit guard; v2.1.337 added "Run in background" for running skills (`background: false` keeps it in conversation); v2.1.336 fixed `disable-model-invocation: true` refusals; v2.1.334 fixed nested-braces expansion in `paths`.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.347) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.347) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.347) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.334–v2.1.347) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-16 10:03 AM PKT] Claude Code v2.1.348

No new drift detected — frontmatter fields (20) and bundled skills (31 in report vs 12 named on Skills page, full reference on Commands page) are unchanged from previous run. No new bundled skills or frontmatter fields in v2.1.339–v2.1.348. Version badge updated v2.1.347 → v2.1.348, Last Updated date updated Dec 15 → Dec 16. Ten recurring ON HOLD items continue.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.339–v2.1.348) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.339–v2.1.348) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.339–v2.1.348) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.339–v2.1.348) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |

---

## [2026-12-18 10:03 AM PKT] Claude Code v2.1.352

No new frontmatter fields or bundled skills in v2.1.340–v2.1.352 (frontmatter 20/20 match; `/eval-builder` already tracked). One new description drift (`design-sync`). Version badge v2.1.348 → v2.1.352. Ten recurring ON HOLD items continue; no removals executed.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — confirmed alias of `/code-review` since v2.1.223; skills page states "Its alias `/review` is also bundled" confirming alias-only status; row 15 description still describes pre-v2.1.223 standalone fast-single-pass PR review behavior. Count should update 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — official docs state "A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`", classifying it as a built-in command reachable via Skill tool, not a distinct bundled skill; commands reference carries no [Skill] marker; no changelog corroboration of removal in last 10 versions (v2.1.340–v2.1.352) | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review before removing or reclassifying) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — commands reference does not mark it [Skill]; official docs list it as a built-in command requiring v2.1.252+; docs-rendering inconsistency persists across multiple runs; no changelog corroboration of removal in last 10 versions (v2.1.340–v2.1.352) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review before removing or reclassifying) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — commands reference does not mark it [Skill]; docs describe it as "a skill from a built-in plugin, which you can turn off in `/plugin`"; no changelog corroboration of removal in last 10 versions (v2.1.340–v2.1.352) | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review before removing or reclassifying) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — commands reference does not mark it [Skill]; confirmed bundled via changelog v2.1.281 "the bundled artifact-design skill"; appears model-invoked only; no changelog corroboration of removal in last 10 versions (v2.1.340–v2.1.352) | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review before removing or reclassifying) |
| 6 | MED | Description Update | Update `loop` row: description says "up to 3 days" but `/loop` has run for up to 30 days since v2.1.329 — update to "up to 30 days" | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | LOW | Potential New Skill | Investigate `computer-use` as a possible bundled skill — v2.1.332 changed it to a "reserved skill name on Macs with computer use on", suggesting a bundled implementation exists on Mac; not explicitly listed as bundled in official docs or changelog | ✋ ON HOLD (recurring from 2026-11-30; reserved-name vs bundled-skill ambiguity; needs human review before adding) |
| 8 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 9 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Potential New Skill | Investigate `ship-local` — appears in name-conflict table in official docs alongside `ship` and `steward`; no description or version available yet | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context — no description, no version introduced; needs human review before adding) |
| 11 | MED | Description Update | Update `design-sync` row (12): v2.1.349 changed `/design-sync` to publish only to Design System artifacts (standalone Claude Design closed); report still says "upload it to Claude Design… closes December 14, 2026". Docs now say "Publish your repo's React design system to claude.ai as a Design System artifact" | ✋ ON HOLD (autonomous run defers description edits to human review) |

---

## [2026-12-19 10:02 AM PKT] Claude Code v2.1.353

No new frontmatter fields (20/20 match) or bundled skills in v2.1.341–v2.1.353 (`/eval-builder` already tracked). Eleven recurring ON HOLD items continue; no removals or description edits executed. Version badge v2.1.352 → v2.1.353.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — plain command in commands reference, still invocable via Skill tool; not removed upstream | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not labelled Skill in commands reference; changelog v2.1.261 confirms introduction | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin, not labelled bundled Skill | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — not in commands reference; changelog v2.1.281 still calls it bundled | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design closed (v2.1.349); docs now say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears in docs name-conflict table; no description/version available | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context) |

---

## [2026-12-20 10:02 AM PKT] Claude Code v2.1.353

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.341–v2.1.353 (`/eval-builder` already tracked; v2.1.349 removal of `/design-login`, `/design consent`, `/design revoke` was never in our table). Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still available in live sessions and called bundled in changelog v2.1.281 | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears in docs name-conflict table; no description/version available | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context) |

---

## [2026-12-21 10:03 AM PKT] Claude Code v2.1.353

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.341–v2.1.353 (`/eval-builder` already tracked). Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still available in live sessions and called bundled in changelog v2.1.281 | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears in docs name-conflict table; no description/version available | ✋ ON HOLD (recurring from 2026-11-25; insufficient docs context) |

---

## [2026-12-22 10:02 AM PKT] Claude Code v2.1.354

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.345–v2.1.354 (`/eval-builder` already tracked; v2.1.349 removed `/design-login`, `/design consent`, `/design revoke`, never tracked). Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still available in live sessions and called bundled in changelog v2.1.281 | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; agent suggests closing as not a bundled skill | ✋ ON HOLD (recurring from 2026-11-25; closure suggested, awaiting human review) |

---

## [2026-12-23 10:02 AM PKT] Claude Code v2.1.357

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.348–v2.1.357 (v2.1.349 removed `/design-login`, `/design consent`, `/design revoke`, never tracked). Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested, awaiting human review) |

---

## [2026-12-24 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358 (v2.1.358 only changes a Windows auto-mode `rm` check). Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent suggests closing the `ship-local` item as not a bundled skill.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested, awaiting human review) |

---

## [2026-12-25 10:03 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing the `ship-local` item as not a bundled skill.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332) | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2026-12-26 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing the `ship-local` item as not a bundled skill.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332); no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2026-12-27 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing the `ship-local` item as not a bundled skill.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332); no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2026-12-28 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing the `ship-local` item as not a bundled skill.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332); no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2026-12-29 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing the `ship-local` item as not a bundled skill (appears only as an example user-skill name in the docs).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill (reserved skill name on Macs since v2.1.332); no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — appears only in docs name-conflict table as an example user-skill name; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2026-12-30 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent notes `ship-local` appears in the docs name-conflict table as a reserved name (not a bundled skill); closure still suggested.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill; no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — only a reserved name in docs name-conflict table; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2026-12-31 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again notes `ship-local` and `computer-use` are not marked Skill in the commands reference; closure suggested.

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.329) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill; no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — only a reserved name in docs name-conflict table; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2027-01-01 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing `ship-local` and leaving `computer-use` out (neither marked Skill in commands reference).

| # | Priority | Type | Action | Status |
|---|----------|------|--------|--------|
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.330; agent corrected earlier v2.1.329 citation) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill; no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — only a reserved name in docs name-conflict table; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |

---

## [2027-01-02 10:02 AM PKT] Claude Code v2.1.358

No drift detected: frontmatter fields 20/20 match official docs; no bundled skills added or removed in v2.1.349–v2.1.358. Eleven recurring ON HOLD items continue; no removals or description edits executed in this autonomous run. Agent again suggests closing `ship-local` and leaving `computer-use` out (neither marked Skill in commands reference).

| # | Priority | Type | Action | Status |
| 1 | HIGH | Removed Skill | Remove `review` (row 15) — alias of `/code-review` since v2.1.223; row description stale. Count would go 31→30 after removal | ✋ ON HOLD (recurring from 2026-07-30; autonomous run cannot remove without human review) |
| 2 | MED | Potential Removed Skill | `security-review` (row 16) — built-in command invocable via Skill tool, not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-07-30; awaiting human review) |
| 3 | MED | Potential Removed Skill | `skill-doctor` (row 18) — not marked Skill in commands reference; docs say requires v2.1.252+ while report says introduced v2.1.261 (version conflict to verify) | ✋ ON HOLD (recurring from 2026-09-15; awaiting human review) |
| 4 | MED | Potential Removed Skill | `plugin-authoring` (row 25) — skill from a built-in plugin (v2.1.287+), not marked Skill in commands reference | ✋ ON HOLD (recurring from 2026-10-17; awaiting human review) |
| 5 | MED | Potential Removed Skill | `artifact-design` (row 24) — absent from both docs pages; still called bundled in changelog v2.1.281, evidence favours keeping | ✋ ON HOLD (recurring from 2026-11-14; awaiting human review) |
| 6 | MED | Description Update | Update `loop` row: "up to 3 days" → "up to 30 days" (since v2.1.330; agent corrected earlier v2.1.329 citation) | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 7 | MED | Description Update | Update `design-sync` row (12): standalone Claude Design has closed (v2.1.349); docs say publish as a Design System artifact | ✋ ON HOLD (recurring from 2026-12-18; autonomous run defers description edits to human review) |
| 8 | LOW | Potential New Skill | Investigate `computer-use` as possible bundled skill; no Skill-marked entry in commands reference | ✋ ON HOLD (recurring from 2026-11-30; needs human review) |
| 9 | LOW | Description Update | Add alias note to `code-review` row: `/review` is an alias since v2.1.223 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 10 | LOW | Description Update | Add alias note to `doctor` row: `/checkup` is an alias since v2.1.205 | ✋ ON HOLD (recurring from 2026-11-23; autonomous run defers description edits to human review) |
| 11 | LOW | Potential New Skill | Investigate `ship-local` — only a reserved name in docs name-conflict table; closure suggested | ✋ ON HOLD (recurring from 2026-11-25; closure suggested again by agent, awaiting human review) |
