# Formatting: Layout, Typography, Dates, Contact, Structure

Two audiences, both of which must succeed: a human skimming for 30 seconds, and an ATS parsing text out of a PDF.

## Layout

- **Single column.** Multi-column layouts and sidebars are the most common cause of garbled ATS extraction, because text order becomes ambiguous. They also fragment the human's reading path.
- **No icons, images, graphics, logos, photos, headshots, or skill rating bars.** Skill bars in particular convey nothing — "Python ▓▓▓▓░" means whatever the reader wants it to mean.
- **No tables for layout** where avoidable, for the same parsing reason.
- **Don't indent sections or bullet points.** Bullets already create indentation; adding more compounds it and eats horizontal space.
- **Bullet points, not paragraphs.** A paragraph on a resume goes unread.
- **Clear section separation.** Consistent white space between sections, between jobs, and between projects. A horizontal rule under section headings works well.
- **One page**, unless 10+ years of experience. Rule of thumb: one page per decade.

## Typography

- **Font:** modern and readable — Calibri, Bitstream Charter / XCharter, Arial, Lato, Helvetica. The bundled template uses XCharter.
- **Size:** 10.5pt minimum. Below that you're cramming.
- **Color:** black. Grey text is harder to read and can vanish in greyscale printing. Avoid very thin weights.
- **No justified text.** Justification stretches inter-word spacing unevenly and creates rivers of white space. Left-align (ragged right).
- **No italics** — they reduce readability at small sizes.
- **Don't bold keywords inside bullets.** It's distracting and the emphasis fights the sentence. Bold is for structural elements: job title, company, section headings, dates.
- **Italics, bold, and ALL CAPS should be used sparingly and never stacked.** Emphasizing everything emphasizes nothing.
- **Margins:** 0.4 inches minimum on all sides; the bundled template uses 0.5 in. Line spacing at least 1.07.
- **Enough white space.** No cramming. If content doesn't fit, cut content — don't shrink margins to 0.2 in.

## Dates

- Use **Present**, not ~~Current~~, ~~Now~~, or ~~Ongoing~~.
- **Don't mix formats.** If you use months, use them everywhere.
- **No seasons or semesters.** March 2022, not ~~Winter 2022~~ or ~~Spring Semester 2022~~.
- **No specific days.** ~~January 1, 2023~~ → January 2023.
- **No abbreviated years.** 2023, not ~~'23~~.
- **No numeric months.** ~~9/2013~~ → Sept 2013.
- **Correct month abbreviations** (Yale library standard): Jan, Feb, Mar, Apr, **May**, **June**, **July**, Aug, **Sept**, Oct, Nov, Dec. Note that May, June, and July are not abbreviated, and September abbreviates to **Sept**, not Sep.
- **No periods after abbreviated months.** Sept, not ~~Sept.~~
- **En dashes for ranges**, not hyphens or the word "to": June 2022 – Present.
- **Spaces around the en dash:** `Mar 2012 – Mar 2022`, not `Mar 2012–Mar 2022`.
- **Right-align dates to the right margin.** Use a tab stop or `\hfill`, never a run of spaces — spaces break alignment at different zoom levels and confuse parsers.

## Section order

Career stage determines the order. Put the strongest evidence first.

| Situation | Order |
|---|---|
| Graduated, working full-time | Work Experience → Skills → Education, or Skills → Work Experience → Education |
| Student / new grad with some experience | Education → Work Experience → Skills |
| Student / new grad, thin work experience | Education → Work Experience → Projects → Skills |
| No technical work experience | Education → Projects → Work Experience → Skills |
| No work experience at all | Education → Projects → Volunteer/Extracurriculars → Skills |
| Senior (10+ years) | Experience first, Education last |

**Do not include a summary or profile section** unless you're senior/staff or above, changing careers, or explaining an employment gap or return to the workforce. For everyone else it's space spent restating what the resume already shows.

**Do not include a References section.** "References available upon request" is assumed and wastes a line.

**Do not include an Objective section.** It tells the reader what you want; they're reading to find out what you offer.

## Contact information

Keep it to one line under your name. Four items maximum.

**Include:**
- Name
- One email address — Gmail or Outlook. Not AOL, Hotmail, or Yahoo, which read as dated. Don't use a college email after graduating unless the school name carries real weight.
- GitHub, only if it has populated repos with real READMEs
- Portfolio or personal site, only if current

**Security clearance** goes here, near your name — e.g. "Top Secret / SCI eligible with CI Polygraph". It's a screening filter and belongs where a filter is seen.

**Citizenship or work authorization** goes here if your name or your education/work history doesn't make it obvious you can work in the target country — e.g. "US Citizen", "US Permanent Resident", "Canadian Citizen". This directly answers the sponsorship question that would otherwise cause a silent rejection. This is the wiki's strongest recommendation for internationally-mobile candidates.

**Omit:**
- Physical address and ZIP code
- City/state, unless the job is in that city. A non-local location invites bias.
- LinkedIn — almost nobody clicks it, and they can search your name
- Phone number — processes don't start with cold calls, and a non-local area code invites the same bias as an address. If you include it, no "Phone:" / "Cell:" / "Mobile:" prefix, and no +1 within the US/Canada.
- An empty GitHub profile. A link to nothing is worse than no link.

**Formatting of links:**
- Plain text, not masked hyperlinks. Write `github.com/username`, not a word hyperlinked to it — the URL must survive being printed.
- No labels: `name@gmail.com`, not `Email: name@gmail.com`.
- No `https://www.` prefix.
- Don't underline, italicize, or color them differently from surrounding text.

## The one-page rule

Why it holds for nearly everyone:

- Most resumes posted for review don't need a second page. Once irrelevant content is cut, many people struggle to fill one page with genuinely relevant technical material.
- A poorly formatted multi-page resume padded with filler reads worse than a tight single page.
- Readers spend proportionally *less* effort per page on longer resumes, not more.

If you're straining to fit, cut the least relevant content — even if it's technical — and move it to a portfolio. If you genuinely need two pages, you should be at a level where you'd be considered for a senior or staff role.

## ATS reality check

The mythology around ATSs causes more harm than the systems do.

- An ATS is a **database and search tool** used by recruiters, not an automated rejection engine. Resumes are rarely auto-rejected on keyword score alone.
- The real failure mode is **bad parsing**: multi-column layouts, text inside images, header/footer contact info, and unusual fonts producing mangled fields.
- **Never use invisible white keyword text.** It's detectable, it's read as dishonest, and it fails immediately on the human read.
- **Keyword relevance still matters** — but the honest version: use the actual terminology from the job description for skills you genuinely have, and make sure skills named in your Skills section also appear in your bullets.
- A plain, well-structured, text-based PDF parses correctly in essentially every ATS. That's the whole trick.

## Templates

`assets/template.tex` — the official r/EngineeringResumes LaTeX template (MIT licensed, included with its license). Compiles to the layout shown in `assets/template-preview.png`. Key parameters: 11pt XCharter, letterpaper, 0.5 in margins, `\raggedright`, `hidelinks`, `glyphtounicode` for Unicode-clean machine-readable output.

For A4 (outside North America), change `letterpaper` to `a4paper` in the geometry options.

A Google Docs version exists in the subreddit wiki. If using it, edit in Google Docs and export to PDF — downloading as .docx and editing in Word breaks the formatting.

**Always submit as PDF** unless the application explicitly demands .docx. PDFs render identically everywhere; Word documents reflow.
