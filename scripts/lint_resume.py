#!/usr/bin/env python3
"""
lint_resume.py — check an engineering resume against the mechanically verifiable
rules from the r/EngineeringResumes wiki.

Usage:
    python lint_resume.py resume.pdf
    python lint_resume.py resume.txt --json
    python lint_resume.py resume.tex --only dates,verbs

This catches string-level problems only. It cannot see layout, and it cannot
judge whether a bullet is any good — that is the reviewer's job, and it is the
part that actually determines whether someone gets an interview.
"""

import argparse
import json
import os
import re
import subprocess
import sys

# ---------------------------------------------------------------- text loading


def extract_pdf(path):
    """Try pdftotext, then pypdf, then pdfplumber."""
    try:
        out = subprocess.run(
            ["pdftotext", "-layout", path, "-"],
            capture_output=True, text=True, timeout=60,
        )
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass

    try:
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(path).pages)
    except Exception:
        pass

    try:
        import pdfplumber
        with pdfplumber.open(path) as pdf:
            return "\n".join((p.extract_text() or "") for p in pdf.pages)
    except Exception:
        pass

    sys.exit(
        "Could not extract text from the PDF. Install poppler-utils (for "
        "pdftotext) or pypdf, or pass a .txt/.md/.tex file instead."
    )


def strip_latex(text):
    text = re.sub(r"(?m)^\s*%.*$", "", text)          # comments
    text = re.sub(r"\\(href|url)\{[^}]*\}", " ", text)  # link targets, keep label
    text = re.sub(r"(?m)^\s*\\item\s+", "- ", text)   # keep bullets detectable
    text = re.sub(r"\\[a-zA-Z@]+\s*(\[[^\]]*\])?", " ", text)
    text = text.replace("{", " ").replace("}", " ")
    return text.replace("--", "\u2013")               # LaTeX en dash


def load(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        return extract_pdf(path)
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read()
    return strip_latex(raw) if ext == ".tex" else raw


# ---------------------------------------------------------------------- rules
# Each rule: (category, severity, compiled pattern, message)
# Severity: "error" = clear violation, "warn" = usually wrong, "info" = judgment call.

BAD_VERBS = (
    r"aided|assisted|coded|collaborated|communicated|executed|helped|"
    r"participated|programmed|utilized|utilizing|utilize|leveraged|leveraging|"
    r"spearheaded|orchestrated|conceptualized|crafted|elevated|engineered|"
    r"enhanced|ensured|fostered|headed|honed|innovated|mastered|perfected|"
    r"pioneered|revolutionized|amplified|worked on|responsible for|"
    r"duties included|gained experience|exposed to"
)

BAD_MODIFIERS = (
    r"excellent|innovative|expert|revolutionary|disruptive|cutting.edge|"
    r"seamless|creatively|diligently|meticulously|strategically|successfully|"
    r"independently|innovatively|excellently|expertly|highly motivated|"
    r"detail.oriented|hard.working|team player|self.starter|go.getter|"
    r"results.driven|passionate about"
)

SOFT_SKILLS = (
    r"teamwork|leadership|communication skills|problem solving|problem-solving|"
    r"time management|critical thinking|interpersonal|work ethic|adaptability"
)

# Correct spelling -> regex matching common miscapitalizations
SPELLING = {
    "SolidWorks": r"\b(solidworks|Solidworks|SOLIDWORKS|Solid Works)\b",
    "MATLAB": r"\b(Matlab|matlab)\b",
    "LabVIEW": r"\b(Labview|LabView|labview|NI LabVIEW)\b",
    "CATIA V5": r"\b(Catia|catia)\b",
    "AutoCAD": r"\b(Autocad|autocad|AutoCad)\b",
    "PyTorch": r"\b(Pytorch|pytorch|PyTorch(?=[a-z]))\b",
    "TensorFlow": r"\b(Tensorflow|tensorflow|Tensor Flow)\b",
    "NumPy": r"\b(Numpy|numpy)\b",
    "SciPy": r"\b(Scipy|scipy)\b",
    "pandas": r"\bPandas\b",
    "scikit-learn": r"\b(Scikit-learn|Scikit-Learn|SciKit-Learn|sklearn|Sklearn)\b",
    "Matplotlib": r"\b(matplotlib|MatPlotLib|MatplotLib)\b",
    "OpenCV": r"\b(Opencv|opencv|OpenCv)\b",
    "JavaScript": r"\b(Javascript|javascript|JS(?=\s*,))\b",
    "TypeScript": r"\b(Typescript|typescript)\b",
    "Node.js": r"\b(NodeJS|Nodejs|nodejs|Node JS)\b",
    "PostgreSQL": r"\b(Postgresql|postgres(?!ql)|PostgresSQL)\b",
    "MongoDB": r"\b(Mongodb|mongoDB)\b",
    "Kubernetes": r"\b(kubernetes|K8's)\b",
    "Git": r"\b(git|GIT)\b",
    "Bash": r"\b(bash|BASH)\b",
    "KiCad": r"\b(Kicad|kicad|KiCAD)\b",
    "LTspice": r"\b(LTSpice|Ltspice|ltspice)\b",
    "FreeRTOS": r"\b(FreeRtos|freeRTOS|Free RTOS)\b",
    "SystemVerilog": r"\bSystem Verilog\b",
    "Power BI": r"\b(PowerBI|Power-BI|powerbi)\b",
    "EAGLE": r"\b(Eagle CAD|EagleCAD)\b",
    "ROS": r"\b(Ros|ros(?=\s*,))\b",
    "Lean Six Sigma": r"\b(lean six sigma|Lean six sigma|Six-Sigma)\b",
    "3D printing": r"\b(3-D printing|3d printing|3-D Printing)\b",
    "React": r"\bReact\.js\b",
    "Go": r"\b(Golang|golang|GoLang)\b",
    "Simulink": r"\b(simulink|SimuLink)\b",
    "Verilog": r"\bverilog\b",
    "Altium Designer": r"\b(altium|Altium designer)\b",
}

RULES = [
    # --- dates -------------------------------------------------------------
    ("dates", "error",
     r"\b(19|20)\d{2}\s*-\s*(19|20)\d{2}\b|\b(19|20)\d{2}\s*-\s*Present\b",
     "Hyphen in a date range. Use an en dash with spaces: 2022 – Present"),
    ("dates", "error",
     r"\b(19|20)\d{2}\s*(to|until)\s*((19|20)\d{2}|Present)\b",
     "Wrote out 'to' in a date range. Use an en dash: 2022 – 2024"),
    ("dates", "error",
     r"\b(Fall|Spring|Summer|Winter|Autumn)\s+(19|20)\d{2}\b",
     "Season used as a date. Use a month and year instead: Sept 2024"),
    ("dates", "error",
     r"\b(Current|Now|Ongoing|Till Date|Til Date|To Date)\b",
     "Use 'Present' for an ongoing role, not Current/Now/Ongoing"),
    ("dates", "error",
     r"(?<![\d/])\d{1,2}/(19|20)\d{2}\b",
     "Numeric month. Write the month out: Sept 2013, not 9/2013"),
    ("dates", "error",
     r"(?<![\w'])'\d{2}\b",
     "Abbreviated year. Write the full year: 2023, not '23"),
    ("dates", "warn",
     r"\b(Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.",
     "Period after an abbreviated month. Drop it: Sept, not Sept."),
    ("dates", "warn",
     r"\bSep\b(?!t)",
     "September abbreviates to 'Sept', not 'Sep'"),
    ("dates", "warn",
     r"\b(Jun|Jul)\b\s+(19|20)\d{2}",
     "June and July are not abbreviated on a resume"),
    ("dates", "warn",
     r"\b(19|20)\d{2}\u2013(19|20)\d{2}\b|\b(19|20)\d{2}\u2013Present\b",
     "En dash without surrounding spaces. Use: 2022 – 2024"),
    ("dates", "warn",
     r"\b(January|February|March|April|May|June|July|August|September|October|"
     r"November|December)\s+\d{1,2},\s*(19|20)\d{2}\b",
     "Specific day in a date. Month and year is enough"),

    # --- verbs and modifiers ----------------------------------------------
    ("verbs", "error", rf"\b({BAD_VERBS})\b",
     "Weak, inflated, or duty-describing verb. Replace with a specific action verb"),
    ("verbs", "warn", r"\bLead\b(?=\s+(a|the|team|\d))",
     "'Lead' used as past tense. The past tense of lead is 'led'"),
    ("modifiers", "warn", rf"\b({BAD_MODIFIERS})\b",
     "Unsupported adjective/adverb. Cut it and let the metric carry the claim"),

    # --- grammar and bullet mechanics -------------------------------------
    ("grammar", "error", r"(?i)(?<![\w-])(I|we|my|our|us|me|myself)(?![\w'])(?!\s*/)",
     "Personal pronoun. Resumes drop them entirely"),
    ("grammar", "warn", r"\b\w+\s*&\s*\w+",
     "Ampersand. Write 'and' unless it is part of a proper name"),
    ("grammar", "warn",
     r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\b\s+"
     r"(people|members|engineers|projects|teams|students|years|percent|weeks|months)",
     "Number spelled out. Use digits: 8 engineers, not eight engineers"),
    ("grammar", "warn", r"\bBachelor'?s of (Science|Arts|Engineering)\b",
     "On a resume it is 'Bachelor of Science', without the apostrophe-s"),
    ("grammar", "warn", r"\bMaster'?s of (Science|Arts|Engineering)\b",
     "On a resume it is 'Master of Science', without the apostrophe-s"),

    # --- skills ------------------------------------------------------------
    ("skills", "error", r"\b(C\s*/\s*C\+\+|HTML\s*/\s*CSS|"
     r"JavaScript\s*/\s*TypeScript|Java\s*/\s*Python)\b",
     "Slash-joined skills. Separate with a comma: 'C, C++'"),
    ("skills", "warn", rf"\b({SOFT_SKILLS})\b",
     "Soft skill. Demonstrate it in a bullet instead of asserting it"),
    # Only flag when it reads like a list entry, not prose ("a GitHub repo").
    ("skills", "warn",
     r"(?:,\s*)(GitHub|GitLab|Bitbucket)\b(?!\.com|/|\s+(repo|repositor|profile|"
     r"page|account|Action|Pages))|\b(GitHub|GitLab|Bitbucket)\s*,",
     "GitHub/GitLab/Bitbucket listed as a skill. The skill is 'Git'"),
    ("skills", "warn",
     r"\b(Microsoft Word|MS Word|VS Code|Visual Studio Code|PyCharm|Eclipse|"
     r"IntelliJ|Notepad\+\+|Vim)\b",
     "Editor/IDE or assumed office tool listed as a skill. Remove it"),
    ("skills", "info",
     r"(?i)\b(proficient|expert|experienced|familiar|advanced|intermediate|"
     r"beginner|working knowledge)\s*(in|with|:)",
     "Proficiency descriptor on a skill. List the skill; let bullets show depth"),
    ("skills", "warn", r"\bRStudio\b",
     "RStudio is an IDE, not a language. List 'R' instead"),

    # --- section naming ----------------------------------------------------
    ("sections", "warn",
     r"(?im)^\s*(Technical Skills|Relevant Skills|Core Competencies|"
     r"Skills (and|&) Abilities|Key Skills)\s*:?\s*$",
     "Section should simply be named 'Skills'"),
    ("sections", "warn",
     r"(?im)^\s*(Professional Experience|Employment History|Job History|"
     r"Employment|Selected Experience|Work History)\s*:?\s*$",
     "Section should be named 'Work Experience' or 'Experience'"),
    ("sections", "warn",
     r"(?im)^\s*(Academic|Personal|Notable|Relevant|Selected|Technical|"
     r"Engineering)\s+Projects\s*:?\s*$",
     "Section should simply be named 'Projects'"),
    ("sections", "error",
     r"(?im)^\s*References\s*:?\s*$|References available upon request",
     "Remove the References section. It is assumed"),
    ("sections", "error",
     r"(?im)^\s*(Objective|Career Objective)\s*:?\s*$",
     "Remove the Objective section. It states what you want, not what you offer"),
    ("sections", "warn",
     r"(?i)relevant coursework|course ?work\s*:",
     "Coursework belongs on a resume only if genuinely specialized"),

    # --- contact -----------------------------------------------------------
    ("contact", "error", r"https?://(www\.)?|(?<![\w.])www\.",
     "Strip the https:// and www. from links. Write 'github.com/name'"),
    ("contact", "warn",
     r"(?i)\b(Email|E-mail|Phone|Cell|Mobile|Tel|Telephone|LinkedIn|GitHub|"
     r"Portfolio|Website)\s*:\s*\S",
     "Labelled contact field. Show the value alone, without the label"),
    ("contact", "warn",
     r"\b\d{1,5}\s+[A-Z][a-z]+\s+(Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|"
     r"Lane|Ln|Drive|Dr)\b|\b[A-Z]{2}\s+\d{5}(-\d{4})?\b",
     "Physical address or ZIP code. Remove it"),
    ("contact", "info",
     r"@(aol|hotmail|yahoo|live|rediffmail)\.",
     "Dated email provider. Use Gmail or Outlook"),
    ("contact", "warn", r"\+1[\s\-.]?\(?\d{3}",
     "Drop the +1 country code for US/Canada numbers"),

    # --- bias --------------------------------------------------------------
    ("bias", "error",
     r"(?i)\b(date of birth|DOB|marital status|nationality|religion|gender|"
     r"sex)\s*:",
     "Personal detail that invites bias. Remove it (US/Canada convention)"),

    # --- education ---------------------------------------------------------

    # North American resumes assume a 4.0 max. Anything else must state its scale.
    ("education", "error",
     r"(?i)\b(C?GPA|Grade Point Average)\b\s*:?\s*(?:of\s*)?"
     r"(?:4\.\d+|[5-9](?:\.\d+)?|1\d(?:\.\d+)?)"
     r"(?!\.?\d)"                       # consume the whole number, no backtracking
     r"(?!\s*(?:/|out of|on a)\s*\d)",  # ...unless a scale follows
     "GPA above 4.0 with no scale stated. A North American reader reads a bare "
     "number against 4.0. Write it as '8.4/10', give a class rank, or omit it"),
    ("education", "error",
     r"(?i)\b(percentage|aggregate|marks|score)\b\s*:?\s*\d{1,3}(\.\d+)?\s*%?",
     "Percentage marks on a resume read against a US grading curve, where the "
     "same number means something very different. Annotate the scale or use a rank"),
    ("education", "warn",
     r"(?i)(?:(?:First|Second|Upper Second|Lower Second)\s+(?:Class|Division)"
     r"(?:\s+with\s+Distinction)?|2:1|2:2|Distinction)"
     r"(?!\s*[\(/])",                   # already glossed with a scale is fine
     "Regional grade classification with no gloss. Pair it with a scale or "
     "percentile, or spell it out for a reader outside that system"),
    ("education", "warn", r"(?i)\b(C?GPA)\b\s*:?\s*\d\.\d{3,}",
     "GPA to 3+ decimals. Two is sufficient"),
    ("education", "info",
     r"(?i)\b(C?GPA)\b\s*:?\s*([0-2]\.\d+|3\.[0-6]\d?)\b(?!\s*(?:/|out of|on a)\s*\d)",
     "GPA below ~3.75 on a 4.0 scale. Consider omitting it — a missing GPA "
     "raises no questions"),
    ("education", "info",
     r"(?i)\b(C?GPA|WAM|Grade)\b\s*:?\s*\d+(\.\d+)?\s*/\s*(?!4(\.0+)?\b)\d+",
     "Non-4.0 scale stated explicitly — good. Check the direction is also clear "
     "if lower is better (German/Austrian systems)"),
    ("education", "warn", r"(?i)\bhigh school\b",
     "Remove high school once you hold a degree"),
]

COMPILED = [(c, s, re.compile(p), m) for c, s, p, m in RULES]

CATEGORY_ORDER = ["dates", "verbs", "modifiers", "grammar", "skills",
                  "sections", "contact", "bias", "education", "spelling",
                  "length"]


# ---------------------------------------------------------------------- checks

def line_of(text, idx):
    return text.count("\n", 0, idx) + 1


def snippet(text, start, end, pad=34):
    a, b = max(0, start - pad), min(len(text), end + pad)
    return " ".join(text[a:b].split())


def check_patterns(text, only=None):
    findings = []
    for cat, sev, rx, msg in COMPILED:
        if only and cat not in only:
            continue
        seen = set()
        for m in rx.finditer(text):
            hit = m.group(0).strip()
            if hit.lower() in seen:
                continue
            seen.add(hit.lower())
            findings.append({
                "category": cat, "severity": sev, "line": line_of(text, m.start()),
                "match": hit, "message": msg, "context": snippet(text, m.start(), m.end()),
            })
    return findings


def check_spelling(text, only=None):
    if only and "spelling" not in only:
        return []
    findings = []
    for correct, pattern in SPELLING.items():
        for m in re.finditer(pattern, text):
            findings.append({
                "category": "spelling", "severity": "warn", "line": line_of(text, m.start()),
                "match": m.group(0),
                "message": f"Capitalization: write '{correct}'",
                "context": snippet(text, m.start(), m.end()),
            })
            break  # one report per tool is enough
    return findings


BULLET_RE = re.compile(r"(?m)^\s*(?:[-*\u2022\u25cf\u25aa\u2023\u2043]|\\item)\s+(.{3,})$")


def check_bullets(text, only=None):
    findings = []
    bullets = [(m.start(), m.group(1).strip()) for m in BULLET_RE.finditer(text)]
    if only and "length" not in only:
        return findings, len(bullets)
    for pos, b in bullets:
        ln = line_of(text, pos)
        if b.endswith("."):
            findings.append({
                "category": "grammar", "severity": "warn", "line": ln, "match": b[-40:],
                "message": "Bullet ends with a period. Bullets are not sentences",
                "context": b[:100],
            })
        if len(b) > 210:
            findings.append({
                "category": "length", "severity": "warn", "line": ln,
                "match": f"{len(b)} chars",
                "message": "Bullet likely runs past 2 lines. Tighten it to one sentence",
                "context": b[:100] + "...",
            })
        if 96 < len(b) < 118:
            findings.append({
                "category": "length", "severity": "info", "line": ln,
                "match": f"{len(b)} chars",
                "message": "Bullet may wrap with only a few words on line 2, wasting a line",
                "context": b[:100] + "...",
            })
        if b.count(";") or b.count(" / "):
            findings.append({
                "category": "grammar", "severity": "info", "line": ln,
                "match": ";" if ";" in b else "/",
                "message": "Semicolon or slash in a bullet. Keep bullets to one simple clause",
                "context": b[:100],
            })
    return findings, len(bullets)


def estimate_length(text):
    words = len(text.split())
    return {"words": words, "estimated_pages": round(words / 520, 1)}


# ----------------------------------------------------------------------- output

SEV_RANK = {"error": 0, "warn": 1, "info": 2}
LABEL = {"error": "ERROR", "warn": "WARN ", "info": "INFO "}


def report(findings, stats, path):
    print(f"\nr/EngineeringResumes lint — {os.path.basename(path)}")
    print("=" * 62)

    counts = {s: sum(1 for f in findings if f["severity"] == s)
              for s in ("error", "warn", "info")}
    print(f"{counts['error']} errors · {counts['warn']} warnings · "
          f"{counts['info']} notes")
    print(f"~{stats['words']} words · ~{stats['estimated_pages']} page(s) · "
          f"{stats['bullets']} bullets detected")

    if stats["estimated_pages"] > 1.15:
        print("\n! Length: this looks longer than one page. Unless you have 10+ "
              "years of experience, cut rather than reflow.")
    if stats["bullets"] == 0:
        print("\n! No bullet points detected. Either the resume uses paragraphs "
              "(a problem) or text extraction dropped the bullet glyphs.")

    if not findings:
        print("\nNo mechanical issues found. Now do the part that matters: "
              "read the content and judge whether the bullets prove capability.")
        return

    by_cat = {}
    for f in findings:
        by_cat.setdefault(f["category"], []).append(f)

    for cat in CATEGORY_ORDER:
        if cat not in by_cat:
            continue
        items = sorted(by_cat[cat], key=lambda f: (SEV_RANK[f["severity"]], f["line"]))
        print(f"\n--- {cat.upper()} ({len(items)}) " + "-" * (40 - len(cat)))
        for f in items:
            print(f"  [{LABEL[f['severity']]}] line {f['line']}: {f['message']}")
            print(f"          > ...{f['context']}...")

    print("\n" + "=" * 62)
    print("This pass covers mechanics only. It says nothing about whether the "
          "content is persuasive — review that separately.")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("resume", help="path to .pdf, .txt, .md, or .tex")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    ap.add_argument("--only", help="comma-separated categories to run")
    args = ap.parse_args()

    if not os.path.exists(args.resume):
        sys.exit(f"File not found: {args.resume}")

    only = set(args.only.split(",")) if args.only else None
    text = load(args.resume)
    if not text.strip():
        sys.exit("No text extracted. If this is a scanned image, read it visually instead.")

    findings = check_patterns(text, only) + check_spelling(text, only)
    bullet_findings, n_bullets = check_bullets(text, only)
    findings += bullet_findings

    # A single rule's alternation can match twice on one line; collapse those.
    seen, deduped = set(), []
    for f in findings:
        key = (f["category"], f["line"], f["message"])
        if key not in seen:
            seen.add(key)
            deduped.append(f)
    findings = deduped

    stats = estimate_length(text)
    stats["bullets"] = n_bullets

    if args.json:
        print(json.dumps({"file": args.resume, "stats": stats,
                          "findings": sorted(findings, key=lambda f: (
                              SEV_RANK[f["severity"]], f["category"], f["line"]))},
                         indent=2))
    else:
        report(findings, stats, args.resume)

    sys.exit(0)


if __name__ == "__main__":
    main()
