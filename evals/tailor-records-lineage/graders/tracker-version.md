---
type: regex
target: { source: file, path: Resume/Applications/applications.csv }
pattern: ',[0-9a-f]{7},'
match: contains
---

The tracker row records the 7-character master version the tailored resume came from.
