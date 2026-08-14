---
name: engineering-resume
description: Review, rewrite, and format engineering resumes against the r/EngineeringResumes wiki standard (US/Canada conventions). Use this skill whenever a resume or CV is uploaded, pasted, or discussed — including "review my resume", "roast my resume", "why am I not getting interviews", "help me write bullet points", "is my resume ATS-friendly", "one page or two", "should I include my GPA/LinkedIn/photo/coursework", "how do I describe this internship or project", or when building a resume from scratch for a software, mechanical, electrical, civil, chemical, aerospace, embedded, or manufacturing role. Also use it for adjacent asks like tailoring a resume to a job description, cutting two pages down to one, or writing STAR/XYZ/CAR bullets, even if the word "resume" is never said.
---

# Engineering Resume Review

Codifies the r/EngineeringResumes subreddit wiki into a repeatable review and drafting workflow. Source: <https://www.reddit.com/r/EngineeringResumes/wiki/index/> (community-maintained, MIT-licensed template).

**Establish the target market before reviewing.** These conventions describe what a **US/Canada reader** expects. That is a fact about the reader, not the applicant — what decides which rules apply is where the person is *applying*, not where they studied. Photos and personal details are conventional in parts of Europe and Asia, two-page CVs are standard in the UK and Australia, and grading scales vary enough that a bare number is routinely misread. If the user is applying outside North America, say so up front and flag which rules to relax rather than silently applying all of them. If they haven't said where they're applying, ask before reviewing.

There are no absolute rules in resume writing. These are strong defaults with reasons attached. When a user pushes back with a good reason, engage with the reason instead of restating the rule.

## Core stance

A resume is a 30-second skim, not a document anyone reads. Every rule below traces back to one of three goals:

1. **Skimmable** — a human finds the important things fast.
2. **Parsable** — an ATS extracts fields without mangling them.
3. **Persuasive** — the content proves the candidate can do the job.

Formatting fixes are cheap and worth doing, but they are not why someone isn't getting interviews. Weak content is. Lead reviews with content, not with margins.

## Workflow

### 1. Get the resume as text

| Input | What to do |
|---|---|
| PDF | Extract text (`pdftotext -layout`, or `pypdf`/`pdfplumber`). Also **render page 1 to an image and look at it** — the layout problems (columns, cramping, inconsistent alignment) are invisible in extracted text. |
| Image / screenshot | Read it visually. Transcribe bullets before critiquing them. |
| .docx / .tex | Read directly. |
| Pasted text | Use as-is, but say that you can't assess layout from text alone. |

If extraction produces jumbled or interleaved text, that is itself a finding: it means the resume is probably multi-column or table-based and an ATS will mangle it too.

### 2. Ask what you can't infer

Do not review in a vacuum. If the user hasn't said, ask for the two or three that actually matter — usually: target role and industry, years of full-time experience (internships don't count), and country/work-authorization situation. Skip questions the resume already answers.

### 3. Run the linter

```bash
python scripts/lint_resume.py <resume.pdf|.txt|.md|.tex> [--json]
```

It catches the mechanically checkable rules — en dashes, banned verbs, capitalization of tool names, pronouns, trailing periods, slash-joined skills, section naming, URL prefixes, soft skills, and grading scales. Treat its output as a **first pass on the cheap stuff**, not the review. It cannot see layout, and it cannot tell you whether a bullet is any good.

### 4. Read the reference files you need

Load only what's relevant:

- `references/content.md` — bullet points, action verbs, STAR/XYZ/CAR, work experience, projects. **This is where most reviews should spend their effort.**
- `references/formatting.md` — layout, typography, dates, contact information, section order, one-page rule, ATS.
- `references/sections.md` — education, skills, portfolios, plus special cases: senior engineers, career changers, security clearance, classified/proprietary work, visa status.
- `references/checklist.md` — final 12-point pass and the tool-name spelling table.

### 5. Write the review

Structure output as:

```
## Verdict
[2-3 sentences: would this get an interview for the target role, and what's the single biggest problem?]

## Content
[Bullet-by-bullet. Quote the original, give a concrete rewrite. This is the bulk of the review.]

## Structure & formatting
[Section order, length, layout, typography.]

## Mechanics
[Linter output, condensed. Don't pad this section — it's the least important.]

## Do these three things first
[Ranked. Highest-leverage changes only.]
```

Rewrite bullets rather than describing what a better bullet would look like. "Add a metric here" is not useful; showing the rewritten bullet is. When you don't know the metric, write the rewrite with a bracketed placeholder — `reducing build time by [X]%` — and ask for the number.

Be direct about weak content. Someone who has been applying for six months without callbacks is not helped by encouragement about their formatting. But separate the resume from the person: the resume is weak, not them, and often the real problem is that the underlying experience needs building, which is a different and more useful conversation.

## Drafting from scratch

When building rather than reviewing, work in this order — content first, formatting last:

1. Dump every job, project, and activity with raw notes on what was actually done. Volume first, editing later.
2. For each, answer: What did I do? How did I do it? What was the result? (see `references/content.md`)
3. Draft bullets in STAR/XYZ/CAR form. Over-write, then cut.
4. Choose section order by career stage (`references/formatting.md`).
5. Pour into the template in `assets/template.tex` (LaTeX) or the Google Docs equivalent.
6. Run the linter, then the checklist.

`assets/template-preview.png` shows the canonical rendered layout — look at it when the user asks what "good" looks like.

## Handling common pushback

These come up constantly. Engage with the reasoning, don't just repeat the rule.

- **"I need two pages."** Almost always the fix is cutting weak content, not adding a page. Real exception: senior/staff level with 10+ years, or academic CVs, or markets where two pages is standard.
- **"But ATS keyword-stuffing works."** Modern ATSs are search-and-filter tools used by humans, not automated rejection robots. Invisible white text and keyword walls fail on the human read, which is the read that decides.
- **"My resume looks boring."** That's the goal. Distinctive formatting competes with the content for the reader's attention. Design flair is defensible for frontend/UX/industrial-design roles and nowhere else.
- **"Everyone says put LinkedIn/phone/address."** These are defaults, not requirements. The wiki's position is that they consume space and can invite location bias. It's a judgment call, not a violation.
