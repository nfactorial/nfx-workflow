# Spec body-rules changelog

Changes to the body rules in [template.md](template.md), [terms.md](terms.md), [folders.md](folders.md),
[later-work.md](later-work.md), [spec-skeletons.md](spec-skeletons.md) and
[change-skeletons.md](change-skeletons.md), newest first (rules: `L-version`, below).
Process-rule changes are not recorded here.

## Rules `L-version`

- **Body rules are versioned; process rules are not.** `L-versioned` The current version is
  stated once, at the top of `template.md`. Each spec and index states the version it complies
  with (`T-version`).
- **An additive change keeps the version:** `L-additive` one after which every document that
  complied still complies (a new optional section, a looser rule).
- **A breaking change bumps it:** `L-breaking` one that can make a complying document
  non-compliant (a new required header field, a stricter rule, a renamed section). Breaking
  changes are batched and released together, rarely, because each bump makes every older
  document old-format.
- **Every body-rule change is recorded** `L-changelog` in `changelog.md`, newest first:
  version, date, what changed, and whether it is additive or breaking.

## Versions

| Version | Date | Change | Kind |
|---|---|---|---|
| v1 | 2026-12-23 | `T-record` and `T-background` are removed, other rules holding what they said: `T-now`, `T-change` and `T-newspec` for `T-record`; `T-header` and `T-because` for `T-background`, `T-because` having taken over that its clause is the only reasoning a spec holds. | additive |
| v1 | 2026-12-23 | *Report item letters*: **G** also marks a conflict between the design and the spec or code. | additive |
| v1 | 2026-12-23 | `T-folders`: when no folder fits a new spec, or it is unclear which does, the spec goes in the nearest area's folder or in a new one named for what the thing does, and the report says so, in place of asking the user. | additive |
| v1 | 2026-11-16 | The body rules are frozen for release: v0's rules, unchanged. A v0 document converts by its `Template` line alone. | breaking (every v0 document is old-format) |
