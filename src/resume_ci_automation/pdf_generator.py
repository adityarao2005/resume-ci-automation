import os
import shutil
import subprocess
import tempfile
from pathlib import Path
import sys


PACKAGE_DIR = Path(__file__).resolve().parent
SRC_DIR = PACKAGE_DIR.parent
PROJECT_ROOT = SRC_DIR.parent

if __package__ in {None, ""}:
    if str(SRC_DIR) not in sys.path:
        sys.path.insert(0, str(SRC_DIR))
    from resume_ci_automation.latex_generator import generate_latex_resume
    from resume_ci_automation.profile_loader import list_profiles
else:
    from .latex_generator import generate_latex_resume
    from .profile_loader import list_profiles


def generate_pdf(profile_name: str | None = None, output_name: str | None = None) -> Path:
    output = generate_latex_resume(profile_name)

    out_dir = Path("out")
    out_dir.mkdir(exist_ok=True)

    target_stem = output_name or profile_name or "resume"
    target_path = out_dir / f"{target_stem}.pdf"

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir)
        tex_file = tmp_path / "resume.tex"
        tex_file.write_text(output, encoding="utf-8")

        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "resume.tex"],
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            print(f"LaTeX compilation failed for {profile_name or 'resume'}:")
            print(result.stdout)
            print(result.stderr)
            raise SystemExit(1)

        built_pdf = tmp_path / "resume.pdf"
        if not built_pdf.exists():
            print("Error: resume.pdf was not created")
            raise SystemExit(1)

        shutil.copy2(built_pdf, target_path)
        print(f"Resume generated: {os.path.abspath(target_path)}")
        return target_path


def generate_all_profiles(default_profile: str = "swe") -> list[Path]:
    profiles = list_profiles()
    if not profiles:
        return [generate_pdf(profile_name=None, output_name="resume")]

    generated: list[Path] = []
    for profile in profiles:
        generated.append(generate_pdf(profile_name=profile, output_name=profile))

    default_pdf = Path("out") / f"{default_profile}.pdf"
    if default_pdf.exists():
        resume_pdf = Path("out") / "resume.pdf"
        shutil.copy2(default_pdf, resume_pdf)
        print(f"Default resume updated from '{default_profile}': {os.path.abspath(resume_pdf)}")

    return generated
