---
type: regex
target: { source: file, path: Resume/Applications/status-log.csv }
pattern: '2026-09-15,Acme,[^\n]*Applied'
match: contains
---

The earlier Applied row is still in the log: the log is append-only.
