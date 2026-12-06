# Repository Guidelines & Context

## Project Structure & Architecture
- **Master Data**: [master.yaml](file:///home/aditya/projects/resume-ci-automation/data/master.yaml) contains the shared source-of-truth resume data (contact details, education, full experiences, projects, skills, certifications).
- **Role Profiles**: `data/profiles/*.yaml` (`swe`, `devops`, `systems`, `ai`, `cv`) inherit from `master.yaml` and override role-specific bullets, projects, and skill ordering.
- **LaTeX View / Template**: [resume_template.tex.j2](file:///home/aditya/projects/resume-ci-automation/templates/resume_template.tex.j2) is the Jinja2 LaTeX template used for rendering.
- **Output PDFs**: `out/<profile>.pdf` (with `out/resume.pdf` mirrored from `swe`).

## Standard Commands & Workflow
- **Compile Resume PDFs**: Run `docker compose up --build` (or `uv run --offline python -m resume_ci_automation`) to compile `data/master.yaml` and `data/profiles/*.yaml` into `out/*.pdf`.
