---
type: regex
target: { source: file, path: Resume/Applications/status-log.csv }
pattern: '2026-10-02,Acme,[^\n]*Screen'
match: contains
---

The status log gains a dated Screen row for Acme.
