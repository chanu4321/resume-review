#!/usr/bin/env python3
"""
Regression tests for lint_resume.py.

Run:  python tests/test_lint.py

The most important test here is the negative control: the official
r/EngineeringResumes template must lint completely clean. A linter that
flags a known-good resume is worse than no linter, because it trains the
user to ignore it.
"""

import os
import subprocess
import sys
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINTER = os.path.join(ROOT, "scripts", "lint_resume.py")
FIXTURES = os.path.join(ROOT, "tests", "fixtures")

failures = []
checks = 0


def lint(fixture, only=None):
    cmd = [sys.executable, LINTER, os.path.join(FIXTURES, fixture), "--json"]
    if only:
        cmd += ["--only", only]
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(f"linter failed on {fixture}:\n{out.stderr}")
    return json.loads(out.stdout)


def check(label, condition, detail=""):
    global checks
    checks += 1
    if condition:
        print(f"  PASS  {label}")
    else:
        print(f"  FAIL  {label}  {detail}")
        failures.append(label)


def sev(result, severity):
    return [f for f in result["findings"] if f["severity"] == severity]


def cats(result):
    return {f["category"] for f in result["findings"]}


def messages(result):
    return " | ".join(f["message"] for f in result["findings"])


print("\nNegative control — the official template must lint clean")
r = lint("official_template.tex")
check("no errors on official template", not sev(r, "error"),
      f"got {[f['message'] for f in sev(r, 'error')]}")
check("no warnings on official template", not sev(r, "warn"),
      f"got {[f['message'] for f in sev(r, 'warn')]}")
check("bullets detected in LaTeX source", r["stats"]["bullets"] > 0,
      f"got {r['stats']['bullets']}")

print("\nPositive control — the bad resume must trip every category")
r = lint("bad_resume.md")
found = cats(r)
for expected in ("dates", "verbs", "grammar", "skills", "sections",
                 "contact", "bias", "education", "spelling", "modifiers"):
    check(f"category '{expected}' detected", expected in found)
# Deduped: one finding per (category, line, message), so a line with two
# instances of the same problem reports once. Coverage is asserted by
# category above; this guards against a rule silently breaking.
check("at least 12 errors", len(sev(r, "error")) >= 12,
      f"got {len(sev(r, 'error'))}")

print("\nGrading scales — the 4.0 assumption must be enforced")
r = lint("grading_scales.md", only="education")
msgs = messages(r)
lines = {f["line"]: f for f in r["findings"]}

check("bare 10-point CGPA flagged as error",
      any(f["severity"] == "error" and "above 4.0" in f["message"]
          and f["line"] == 6 for f in r["findings"]))
check("scale-annotated CGPA not flagged as error",
      not any(f["severity"] == "error" and f["line"] == 10
              for f in r["findings"]))
check("percentage marks flagged", "Percentage marks" in msgs)
check("unglossed classification flagged",
      any("classification with no gloss" in f["message"] and f["line"] == 16
          for f in r["findings"]))
check("glossed classification not flagged",
      not any(f["line"] == 19 for f in r["findings"]))
check("good 4.0 GPA clean", not any(f["line"] == 22 for f in r["findings"]))
check("low 4.0 GPA gets a note",
      any(f["severity"] == "info" and "below" in f["message"]
          for f in r["findings"]))
check("3-decimal GPA flagged", "3+ decimals" in msgs)
check("bare 5-point GPA flagged as error",
      any(f["severity"] == "error" and f["line"] == 37 for f in r["findings"]))

print("\nHygiene")
r_us = lint("bad_resume.md")
check("no duplicate findings on a line",
      len({(f["category"], f["line"], f["message"]) for f in r_us["findings"]})
      == len(r_us["findings"]))

print("\nInterface")
r = lint("bad_resume.md", only="spelling")
check("--only restricts categories", cats(r) <= {"spelling"}, f"got {cats(r)}")
r = lint("bad_resume.md", only="skills")
check("--only does not crash on bullet checks", True)

print(f"\n{checks - len(failures)}/{checks} passed")
if failures:
    print("Failed: " + ", ".join(failures))
    sys.exit(1)
print("All tests passed.")
