---
name: resume-automation
description: Workflow and instructions for compiling resume PDFs, editing master/profile data in data/master.yaml and data/profiles/, and updating templates/resume_template.tex.j2.
---

# Resume Automation Skill

## Core Overview
This repository manages a resume as code. The resume content is separated from visual layout and formatting.

- **Master Data File**: [master.yaml](file:///home/aditya/projects/resume-ci-automation/data/master.yaml)
- **Role Profiles**: `data/profiles/*.yaml` (`swe`, `devops`, `systems`, `ai`, `cv`)
- **Template File**: [resume_template.tex.j2](file:///home/aditya/projects/resume-ci-automation/templates/resume_template.tex.j2)
- **Output PDFs**: `out/<profile>.pdf` (`out/resume.pdf` mirrored from `swe`)

## Key Operations

### 1. Compiling the Resume PDF
To compile the resume into a PDF, run:
```bash
docker compose up --build
```
This renders `data/master.yaml` + `data/profiles/*.yaml` using `templates/resume_template.tex.j2` inside a Docker container and writes `out/<profile>.pdf` (plus `out/resume.pdf` from `swe`).

If Docker is unavailable (or in offline environments with `pdflatex` installed locally), run:
```bash
uv run --offline python -m resume_ci_automation
```

### 2. Updating Resume Content
Edit [data/master.yaml](file:///home/aditya/projects/resume-ci-automation/data/master.yaml) for shared facts/superset entries, and `data/profiles/<role>.yaml` for role-specific tailoring.

> [!IMPORTANT]
> **YAML & LaTeX Formatting Rules**:
> - **Quote strings containing `: ` (colon + space)**: Unquoted YAML list items with `: ` are parsed as mappings instead of strings, bypassing `latex_escape` and breaking LaTeX compilation on `&` or `**`.
> - **Avoid Markdown backticks (`` ` ``)**: `latex_escape` converts `**bold**` to `\textbf{...}`, but does not convert backticks, which render as literal quote marks.

### 3. Modifying Layout or Formatting
Edit [templates/resume_template.tex.j2](file:///home/aditya/projects/resume-ci-automation/templates/resume_template.tex.j2) to modify LaTeX layout, margins, typography, or styling.
