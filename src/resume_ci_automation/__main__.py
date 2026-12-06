import argparse
from pathlib import Path
import sys

PACKAGE_DIR = Path(__file__).resolve().parent
SRC_DIR = PACKAGE_DIR.parent
PROJECT_ROOT = SRC_DIR.parent

if __package__ in {None, ""}:
    if str(SRC_DIR) not in sys.path:
        sys.path.insert(0, str(SRC_DIR))
    from resume_ci_automation.pdf_generator import generate_all_profiles, generate_pdf
else:
    from .pdf_generator import generate_all_profiles, generate_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile resume YAML/profiles into PDFs.")
    parser.add_argument("--profile", help="Compile a single profile from data/profiles/<name>.yaml")
    parser.add_argument("--legacy", action="store_true", help="Compile legacy data/resume.yaml into out/resume.pdf")
    args = parser.parse_args()

    if args.legacy:
        generate_pdf(profile_name=None, output_name="resume")
    elif args.profile:
        generate_pdf(profile_name=args.profile, output_name=args.profile)
    else:
        generate_all_profiles()


if __name__ == "__main__":
    main()
