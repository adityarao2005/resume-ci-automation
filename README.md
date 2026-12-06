# resume-ci-automation
A resume as code automation platform which leverages Python, docker, the power of Git, and GH Actions to version and generate resumes.

The goal of this project is to separate the config/data of your resume and the view/template/UI of your resume.

Want to run it locally? Modify `data/master.yaml`, role profiles in `data/profiles/`, and `templates/resume_template.tex.j2` to your liking and just run to find the generated PDFs in `out/` (`out/<profile>.pdf` and `out/resume.pdf` from `swe`):
```
docker compose up --build
```

Want to have it automated? Already built in, clone & push or fork the repository, modify `data/master.yaml`, `data/profiles/`, and `templates/resume_template.tex.j2`, then push your commits to your repository on GH Actions and watch as GH Actions builds the PDFs in the build artifacts.