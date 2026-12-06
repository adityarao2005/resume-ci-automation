---
name: resume-sync
description: >-
  Human-triggered workflow to propagate updates from data/master.yaml into all
  role-specific profiles in data/profiles/ (swe, devops, systems, ai, cv) and
  compile all target PDFs while enforcing 1-page limits on role resumes.
---

# Resume Profile Sync Workflow

Use this skill when [data/master.yaml](file:///home/aditya/projects/resume-ci-automation/data/master.yaml) has been updated on `main` and the user wants to propagate those changes across all role profiles and regenerate every PDF.

## Procedure

1. **Inspect Master Changes**
   - Review `git diff data/master.yaml` (or read [data/master.yaml](file:///home/aditya/projects/resume-ci-automation/data/master.yaml)) to identify new or updated experiences, metrics, projects, skills, or certifications.
   - Note that shared fields (`name`, `email`, `phone`, `linkedin`, `github`, `website`, `education`, `extra_curriculars`) are **inherited automatically** by profiles that do not override them—no manual sync needed for those.

2. **Tailor & Sync Each Profile**
   - Update each profile in `data/profiles/`:
     - `swe.yaml`: General / Big-Tech SWE (1 page).
     - `devops.yaml`: DevOps / Cloud Infrastructure / Platform / SRE (1 page).
     - `systems.yaml`: Systems / Infrastructure / Low-Level SWE (1 page).
     - `ai.yaml`: AI / Agentic Systems / ML Engineering (1 page).
     - `cv.yaml`: Full Curriculum Vitae (multi-page allowed; inherits everything from `master.yaml`).
   - Follow [resume-iterate](../resume-iterate/SKILL.md) rules: translate internal jargon, keep `Action + Architecture + Impact` phrasing, and avoid 1–3 word orphan wraps.

3. **Compile All Profiles & Verify Page Counts**
   - Run:
     ```bash
     uv run --offline python -m resume_ci_automation
     ```
     (or `docker compose up --build` in Docker environments).
   - Verify page counts for all generated PDFs:
     ```bash
     for f in out/*.pdf; do echo "$f: $(pdfinfo "$f" | awk '/Pages:/ {print $2}') pages"; done
     ```
   - Confirm `out/swe.pdf`, `out/devops.pdf`, `out/systems.pdf`, `out/ai.pdf`, and `out/resume.pdf` are **exactly 1 page**. If any role profile spills to 2 pages, tighten phrasing in that profile YAML and recompile.
