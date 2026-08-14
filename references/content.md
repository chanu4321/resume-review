# Content: Bullet Points, Experience, Projects

The highest-leverage part of any resume review. Formatting fixes take an hour; content fixes take a week and matter ten times more.

## What a bullet must accomplish

Every bullet should do at least one, ideally all three:

1. Show the **technical work** done.
2. Show a **technical challenge** faced and overcome.
3. Show the **impact** of the work.

A bullet that does none of these is a job description, not an accomplishment. The single most common failure mode is restating duties: *"Responsible for maintaining test equipment."* Nobody was ever hired for being responsible for something.

## Bullet mechanics

- **1–2 lines long, aim for one sentence.** Longer bullets don't get read.
- **Start with a strong past-tense action verb.** Present tense only for a current role, and even then past tense is safer and more consistent.
- **No personal pronouns** — *I, we, my, our, us, their*. They're implied.
- **No terminal periods.** Bullets aren't sentences. Be consistent either way, but no-period is the convention.
- **Don't let a bullet wrap to a second line for only 1–4 words.** It wastes a full line of vertical space. Tighten the wording until it fits, or expand it until the second line is substantially full.
- **Don't let words hyphenate across lines.**
- **Avoid sub-bullets.** They clutter and add indentation depth without adding information.
- **Avoid `&`, `/`, and apostrophes** where a word would do. Write "and", not "&".
- **Use digits, not words:** 8, not eight.
- **Order bullets most-impressive-first.** Some readers only get through the first one.
- **Bullets should not extend further right than the right-aligned dates.**

### Adjectives and adverbs to cut

They add length and subtract credibility, because they're assertions rather than evidence.

- Adjectives: ~~excellent, innovative, expert, revolutionary, disruptive, cutting-edge, seamless, robust~~
- Adverbs: ~~creatively, diligently, meticulously, strategically, successfully, independently, innovatively, excellently, expertly~~

If the work was excellent, the metric will show it.

## Action verbs

**Strong:** analyzed, architected, automated, built, created, decreased, designed, developed, implemented, improved, optimized, published, reduced, refactored, debugged, characterized, validated, machined, simulated, specified, migrated, instrumented, benchmarked.

**Weak — these describe presence, not contribution:** aided, assisted, coded, collaborated, communicated, executed, exposed to, gained experience, helped, participated, programmed, ran, used, worked on.

**Inflated — these describe ordinary work in heroic terms and read as padding:** amplified, conceptualized, crafted, elevated, employed, engaged, engineered, enhanced, ensured, fostered, headed, honed, innovated, mastered, orchestrated, perfected, pioneered, revolutionized, spearheaded, transformed.

**Specifically avoid `utilize`.** It's a longer word for "use" that almost always signals a sentence that's been inflated rather than written. Same problem with `leverage` as a verb and `enhance` where `improve` is meant.

Note: **led** is the past tense of *lead*. "Lead a team of 5" on a resume is a typo.

## STAR / XYZ / CAR

Three framings of the same idea: context, action, outcome. Pick whichever makes a given bullet read most naturally — don't force all bullets into one shape.

- **STAR** — Situation, Task, Action, Result
- **XYZ** — Accomplished [X] as measured by [Y] by doing [Z]
- **CAR** — Challenge, Action, Result

**Move metrics toward the front of the bullet** when you have them. `Reduced cycle time 34% by...` lands harder than `...which reduced cycle time by 34%`, because the reader may not finish the line.

### Rewriting examples

These show the transformation, not phrasing to copy.

**Before:** Worked on the data pipeline team and helped with various ETL tasks using Python and Airflow.
**After:** Rebuilt a nightly ETL pipeline in Python and Airflow, cutting job runtime from 6 hours to 40 minutes and eliminating a recurring downstream data-freshness failure.
*Why:* "worked on / helped with" became a specific action; a vague tool list became a measured outcome plus the problem it solved.

**Before:** Responsible for designing brackets in SolidWorks for the chassis subteam.
**After:** Designed and FEA-validated 12 chassis mounting brackets, reducing assembly mass 1.8 kg while holding a 2.5 safety factor under peak cornering load.
*Why:* the CAD tool moved from the point of the bullet to an implementation detail; the engineering judgment (load case, safety factor, mass tradeoff) became the point.

**Before:** Used machine learning to build a model that predicted equipment failures with good accuracy.
**After:** Trained a gradient-boosted classifier on 3 years of vibration telemetry to flag bearing failures 11 days ahead of threshold alarms, raising recall from 0.62 to 0.88 at fixed precision.
*Why:* "good accuracy" is unfalsifiable; naming the metric, the baseline, and the constraint makes it credible.

**Before:** Team member on senior design project building an autonomous rover.
**After:** Implemented the rover's ROS navigation stack, tuning the local planner to hold sub-15 cm path error across a 200 m outdoor course on uneven terrain.
*Why:* team membership is not a contribution; the rewrite names what this person specifically built and how well it worked.

## When the user can't think of anything to write

Walk them through these questions. Have them answer at length first and cut later — editing is easier than generating.

**What did I do?**
- Did I solve a problem? What broke or was missing before?
- Did I work alone or on a team? How big?

**How did I do it?**
- Why that approach over the alternatives?
- What tools, software, standards, or reference material (MATLAB, SolidWorks, ASME Y14.5, IPC-2221)?
- Did I test or validate my design choices? How did the results change the design?

**What were the results?**
- On time? Under budget? By how much?
- Did it actually work? Compared to what baseline?
- What went wrong, and what did I learn?

**The exceeded-goals exercise:** at the start of the project, goals were set. You met them — nobody puts failures on a resume. So: *how* did you meet them, and did you exceed any? Delivered five units in six months? Fine. Delivered them in three months with twice the operating envelope? That's the bullet.

## Integration beats parts lists

Don't throw a bill of materials at the reader. That a project used a Raspberry Pi and a stepper motor says nothing — thousands of resumes say that.

What distinguishes a candidate is **how the pieces were made to work together**: how the control software interfaced with the stepper driver to hold a required positional tolerance, why that architecture was chosen, what failed first. Integration is where engineering judgment lives, and it's what the reader is actually screening for.

## Work Experience section

Name it **Work Experience** or **Experience**. Not "Professional Experience", "Selected Experience", "Employment History", or "Job History".

- **Paid work only.** Research positions belong here too if paid.
- Label internships as internships and contract roles as contract. Ambiguity reads as concealment.
- Order roles and bullets by relevance to the target job, or by impressiveness. Best first.
- **Tailor per application.** Reorder bullets and adjust emphasis to match the job description. Show you can do *this* job.
- **Add context.** Listing positions plus buzzwords isn't enough. What problem, what approach, what result.
- **Don't be humble.** Your resume is not your job description.
- **Don't center a bullet on a piece of software.** Anyone can learn to extrude and mate in SolidWorks. Identifying a capability gap, producing a preliminary design, and driving it through the design process is rarer and more valuable. Software should be an "oh, by the way" wherever possible.
- New grads: demonstrate mastery of fundamental engineering skills before leadership and project-management framing. No team is handing a new grad a department to run — they're screening for someone who can execute basic engineering tasks well and hold a technical conversation.

## Projects section

Name it **Projects**. Not "Academic Projects", "Personal Projects", "Notable Projects", "Relevant Projects", or "Technical Projects".

- For personal projects, extracurriculars, student design teams, and hobbyist work — **not** work projects. Those go under Work Experience.
- Don't put "Project" in a project title; it's redundant.
- Capitalize titles properly (title case).
- Roles, locations, and dates are usually unnecessary. A link to the repo or portfolio page is worth more.
- Don't annotate with "Personal Project" / "Group Project" / "Academic Project".
- Bullet points, not paragraphs.
- Order by relevance and impressiveness.

**What makes a project worth listing:** something real. Not a mandatory course project, not a followed tutorial. Something that solves a problem, has users (you count, if you actually use it), and is maintained rather than abandoned in a repo that hasn't seen a commit in two years. Student competition teams — FSAE, AIAA, rocketry, FRC/FTC mentoring — count and are often stronger than solo projects because they demonstrate working within constraints and deadlines.

**The tradeoff worth naming:** projects matter enormously for students and new grads and progressively less as work experience accumulates. A senior engineer's side projects usually shouldn't displace professional work.

## Handling classified, proprietary, or sensitive work

The technique: **describe the technology and the engineering, omit the identifying specifics.** Choose words deliberately.

Instead of naming a specific program, aircraft, or customer, describe the class of system and the standard it was built against — "developed C++ software for evaluating aircraft subsystems on a [hardware standard]-based test bench" rather than naming the pod, the platform, and the agency. Instead of disclosing a proprietary process, describe its shape and effect — "developed a new process for forming composite parts, reducing lead times 33%" reveals nothing about the layup schedule or cure cycle.

STAR/CAR still applies; you're constraining vocabulary, not abandoning structure. If an interviewer probes deeper than you can go, "I can't discuss that" is a complete and expected answer.

When in doubt, the person to ask is your security officer or legal contact, not a resume reviewer.
