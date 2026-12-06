---
name: resume-iterate
description: >-
  Use this skill when the user provides raw work logs, timelines, or critique and
  asks to iteratively rewrite, optimize, or polish the resume toward a target bar
  (e.g., 90%+ big-tech SWE standard) while keeping a balanced one-page layout.
---

# Resume Iteration Workflow

This skill defines the end-to-end iterative process for transforming raw experience logs or feedback into a high-impact, one-page resume. It builds on [resume-automation](../resume-automation/SKILL.md) (compilation & formatting rules) and [resume-review](../resume-review/SKILL.md) (ATS & recruiter scoring).

## Step-by-Step Process

### 1. Baseline Audit
1. Read [data/master.yaml](file:///home/aditya/projects/resume-ci-automation/data/master.yaml), the target profile in `data/profiles/`, and [templates/resume_template.tex.j2](file:///home/aditya/projects/resume-ci-automation/templates/resume_template.tex.j2).
2. Inspect the current [out/resume.pdf](file:///home/aditya/projects/resume-ci-automation/out/resume.pdf) for page count, text extraction, and visual layout:
   ```bash
   pdfinfo out/resume.pdf | grep Pages
   pdftotext out/resume.pdf -
   pdftoppm -png -r 150 out/resume.pdf /tmp/resume_baseline
   ```
3. View the rendered PNG to identify under-utilized whitespace, 1–3 word orphan line wraps, and underrepresented experiences.

### 2. Synthesize Raw Logs into High-Impact Bullets
1. Group raw timeline entries by **shipped system or engineering theme** rather than listing chronological tasks.
2. Structure each bullet as **Action + Architecture/Stack + Quantified Impact** (latency, time saved, users/devs impacted, PRs/tests). Never invent metrics not present in the user's logs or existing resume.
3. Allocate bullet density proportionally to role duration and impact (e.g., a 16-month co-op with multiple production systems should anchor the Experience section).

### 3. De-jargonize for External Recruiters
1. Replace company-internal acronyms, legacy tool names, or internal process terms (e.g., internal VCS, test-harness acronyms, support-tier codes) with universal engineering terms (`VCS`, `integration tests`, `localization pipeline`, `support platform`).
2. Use restrained bolding: bold quantified outcomes and 1–2 primary architectural anchors per bullet so metrics stand out visually.
3. Ensure `data/master.yaml` and `data/profiles/*.yaml` follow the YAML/LaTeX rules in [resume-automation](../resume-automation/SKILL.md) (quote strings containing `: `, avoid Markdown backticks).

### 4. Optimize One-Page Fit & Line Economy
1. **Fix orphan wraps first**: Tighten phrasing on bullets, coursework, or skill lists that spill 1–3 words onto an extra line before touching layout parameters.
2. **Adjust template spacing conservatively**: Only if content tightening is insufficient, make small, balanced adjustments to margins or vertical spacing in [templates/resume_template.tex.j2](file:///home/aditya/projects/resume-ci-automation/templates/resume_template.tex.j2) without cramping readability.
3. **Sync ATS keywords**: Ensure core technologies demonstrated in Experience/Projects appear cleanly in `skills` without spilling onto an extra line.

### 5. Compile, Visually Verify, and Score
1. Compile [out/resume.pdf](file:///home/aditya/projects/resume-ci-automation/out/resume.pdf) using [resume-automation](../resume-automation/SKILL.md).
2. Verify exact 1-page output (`pdfinfo out/resume.pdf | grep Pages` → `1`), render a fresh PNG with `pdftoppm`, and visually confirm zero orphan wraps and balanced margins.
3. Run a full evaluation using [resume-review](../resume-review/SKILL.md). Repeat Steps 2–5 until the resume reaches the target quality bar (90%+ / Exceptional tier).
