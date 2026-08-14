# engineering-resume

A Claude skill that encodes the [r/EngineeringResumes wiki](https://www.reddit.com/r/EngineeringResumes/wiki/index/) into a repeatable resume review workflow, plus a standalone linter for the rules that can be checked mechanically.

Works as an installable skill for Claude, or as a plain CLI tool if you just want the linter.

## Scope

These conventions target the **United States and Canada**. Other markets differ in ways that matter: photos and personal details are conventional in parts of Europe, two-page CVs are standard in the UK and Australia, and grading scales vary enough that a bare number is routinely misread. The skill flags this rather than applying every rule blindly, but if you're applying outside North America, read `references/formatting.md` and `references/sections.md` before following anything here.

There are no absolute rules in resume writing. These are strong defaults with reasons attached.

## Contents

| Path | What it covers |
|---|---|
| `SKILL.md` | Review workflow, output structure, drafting order, handling pushback |
| `references/content.md` | Bullet points, action verbs, STAR/XYZ/CAR, projects, classified work |
| `references/formatting.md` | Layout, typography, dates, contact info, section order, ATS |
| `references/sections.md` | Education, skills, portfolios, grading scales, senior/career-changer cases |
| `references/checklist.md` | Final 18-point pass, tool capitalization table |
| `scripts/lint_resume.py` | ~55 deterministic rules; reads PDF, txt, md, tex |
| `assets/` | Official LaTeX template, rendered preview, its MIT license |
| `tests/` | Fixtures and regression suite |

## Using the linter

No dependencies for text input. PDF input uses `pdftotext` (poppler-utils) if present, falling back to `pypdf` or `pdfplumber`.

```bash
python scripts/lint_resume.py resume.pdf
python scripts/lint_resume.py resume.tex --only dates,verbs
python scripts/lint_resume.py resume.md --json
```

Findings are graded: `ERROR` is a clear violation, `WARN` is usually wrong, `INFO` is a judgment call.

```
r/EngineeringResumes lint — resume.md
==============================================================
15 errors · 38 warnings · 4 notes
~194 words · ~0.4 page(s) · 7 bullets detected

--- DATES (4) -----------------------------------
  [ERROR] line 17: Season used as a date. Use a month and year instead: Sept 2024
          > ...Acme Corp - Austin, TX Summer 2023 - I utilized Python to...
```

What it catches: en dashes and date formats, weak and inflated verbs, personal pronouns, trailing periods on bullets, slash-joined skills, tool-name capitalization, soft skills, section naming, URL prefixes, labelled contact fields, bias-inviting personal details, and grading scales stated without their scale.

What it does not catch: layout, column structure, visual hierarchy, or whether a bullet is any good. Those need a human or a model reading the rendered page. **Passing the linter is not the same as having a good resume** — the linter only covers mechanics, which are the least important part of a review.

## Grading scales

Worth calling out separately, since it's the most common failure for internationally-educated applicants. North American resumes assume a 4.0 maximum, so a bare number is read against 4.0 regardless of where the degree came from. A 10-point CGPA of 8.4 looks impossible; a German 1.7 looks like a failing grade. The linter flags any GPA above 4.0 with no scale stated, percentage marks, and regional classifications given without a gloss. See `references/sections.md` for the nine-system table and what to do instead.

## Running tests

```bash
python tests/test_lint.py
```

The important one is the negative control: the official r/EngineeringResumes template must lint completely clean. A linter that flags a known-good resume trains people to ignore it.

## Installing as a Claude skill

Package the skill payload and upload the resulting `.skill` file, or place the directory in your skills folder.

```bash
rm -f engineering-resume.skill          # zip APPENDS to an existing archive
cd .. && zip -r engineering-resume.skill engineering-resume \
  -x 'engineering-resume/.git/*' \
     'engineering-resume/tests/*' \
     'engineering-resume/README.md' \
     'engineering-resume/LICENSE' \
     'engineering-resume/.gitignore'
```

Two things that are easy to get wrong here. `zip` merges into an existing archive rather than replacing it, so re-running the build without deleting first silently produces an archive containing both the old and new versions. And entries must be **nested under a top-level `engineering-resume/` directory** — zipping from inside the folder puts `SKILL.md` at the archive root, which is the wrong layout.

Verify before uploading:

```bash
unzip -Z1 engineering-resume.skill | sort | uniq -d   # must print nothing
unzip -l engineering-resume.skill                     # paths start engineering-resume/
```

## Attribution

The guidance here is derived from the r/EngineeringResumes subreddit wiki, which is community-authored by the subreddit's moderators and contributors. This repository restructures that material into skill format and adds a linter; the underlying advice is theirs.

- Wiki: <https://www.reddit.com/r/EngineeringResumes/wiki/index/>
- Wiki mirror: <https://github.com/r-engineeringresumes/subreddit-wiki>
- LaTeX template: <https://github.com/r-engineeringresumes/resume-templates> — MIT, © 2024 r-engineeringresumes. Bundled unmodified at `assets/template.tex` with its license at `assets/TEMPLATE-LICENSE`.

This project is not affiliated with or endorsed by the r/EngineeringResumes moderators.

## License

MIT for the code and the original writing in this repository — see `LICENSE`. The bundled template retains its own MIT license. The wiki material this is derived from remains the work of its authors.
