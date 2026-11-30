---
type: regex
target: { source: file, path: Resume/Applications/applications.csv }
pattern: 'Acme,[^\n]*Screen'
match: contains
---

The application's current status is Screen.
