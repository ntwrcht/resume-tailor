# Tailored Resume — Output Structure

> The target shape for a resume aimed at ONE role. `/tailor` produces this
> from your master resume + a JD, then files it via the resume-library convention at
> `Resume/Tailored/<Category>/<LastName>_<RoleTag>_<Company>_<MonYYYY>.pdf`.
> Order everything by relevance to the JD — the top of page 1 is prime real estate.
> The first line of the filed `.md` is the lineage comment (resume-library, Lineage):
> `<!-- resume-tailor: master <id> · posting <JD copy file name> -->`, then a blank line.

## <Name> · <target title>
<location> · <email> · <LinkedIn> · <GitHub/portfolio>

## Summary
_2 lines, rewritten toward THIS role's #1 need. Mirror the JD's language._

## Skills
_JD must-haves first, exact spelling the JD uses. Only skills backed by real evidence._

## Experience
### <Company> — <Title> (<dates>)
- _Top bullets = the ones matching the JD, quantified (XYZ spine). Most relevant first._

## Projects (if they add JD-relevant evidence)
-

## Education & certifications
-

---
_Coverage note appended by the command inside an HTML comment, like the lineage line, so it stays in the `.md` and never reaches the exported document. The note never contains `--`, which would end the comment early: must-have ratio before → after, and honest gaps._
