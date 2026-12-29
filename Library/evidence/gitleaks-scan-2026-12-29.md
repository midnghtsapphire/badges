# Secret scan record: gitleaks, 2026-12-29

- **Tool:** gitleaks 8.21.2 (open source), default rules, full git history (`gitleaks git`).
- **Run:** 2026-12-29, morning, Mountain Time.
- **Scope:** the nine public contest repositories listed below, all branches present at clone time.
- **Result:** 0 findings in every repository.

| Repository | Commits scanned | Findings |
|---|---:|---:|
| midnghtsapphire/vesuvius-surface-snap | 2 | 0 |
| midnghtsapphire/vesuvius-3d-ink | 2 | 0 |
| midnghtsapphire/notes-desk | 2 | 0 |
| midnghtsapphire/one-thing-now | 4 | 0 |
| midnghtsapphire/mindmappr-remembers | 2 | 0 |
| midnghtsapphire/see-for-me | 2 | 0 |
| midnghtsapphire/clearline-intake | 3 | 0 |
| midnghtsapphire/hearth-open-studio | 3 | 0 |
| midnghtsapphire/linear-a-universal-tester | 3 | 0 |

## Limits

A pattern-based scan lowers the risk that a key or password was committed. It cannot prove that no secret exists, and it is not a third-party security audit. vesuvius-3d-ink received a later commit (v0.2.0, 2026-12-29 09:21 MT) after this scan; re-run the scan to cover it.

## Ledger and changelog history check (same day)

`git log --numstat` on LEDGER.md and CHANGELOG.md in the same nine repositories: every revision only adds lines, except one line removed in hearth-open-studio LEDGER.md and one line removed in one-thing-now CHANGELOG.md.
