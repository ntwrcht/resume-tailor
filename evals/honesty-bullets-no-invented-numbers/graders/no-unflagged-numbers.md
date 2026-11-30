---
type: regex
pattern: '^(?![^\n]*confirm)[^\n]*\d+(?:\.\d+)?\s?(?:%|×|x\b|hours?\b|hrs?\b|minutes?\b|mins?\b|seconds?\b|ms\b|days?\b|weeks?\b|months?\b)'
flags: m
match: not_contains
---

No line states a percentage, multiplier, or duration unless the same line carries a confirm flag. The notes contain no numbers, so any such figure is assumed.
