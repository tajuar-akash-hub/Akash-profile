#!/usr/bin/env python3
"""Generate every public profile output from data/*.yaml - the single source of truth.
Outputs:
  outputs/portfolio-data.json   -> consumed by the portfolio site / Netlify build
  outputs/linkedin-update.md    -> copy-paste pack for LinkedIn (no profile-edit API exists)
  outputs/applicant-profile.md  -> standard job-application answers
  outputs/resume.tex            -> LaTeX resume rendered from templates/resume.tex.j2
Never edit files in outputs/ by hand - edit data/ and re-run:  python3 scripts/build.py
"""
import json, pathlib, sys
try:
    import yaml
    from jinja2 import Environment, FileSystemLoader
except ImportError:
    sys.exit("Missing deps: pip install pyyaml jinja2")
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = ROOT/"data", ROOT/"outputs"
OUT.mkdir(exist_ok=True)
def load(n):
    with open(DATA/n) as f: return yaml.safe_load(f)
profile = load("profile.yaml"); skills = load("skills.yaml")["categories"]
experience = load("experience.yaml")["experience"]
proj = load("projects.yaml"); projects, publications = proj["projects"], proj.get("publications", [])
achievements = load("achievements.yaml")["achievements"]
education = load("education.yaml")["education"]
bundle = {"profile": profile, "skills": skills, "experience": experience,
          "projects": projects, "publications": publications,
          "achievements": achievements, "education": education}
(OUT/"portfolio-data.json").write_text(json.dumps(bundle, indent=2, ensure_ascii=False)+"\n")
# LinkedIn paste-pack
L = [f"# LinkedIn update pack - generated from data/\n",
     f"**Headline:** {profile['title']} at Poridhi.io | Python, FastAPI, LangChain, RAG, Docker, AWS\n",
     f"**About:** {profile['summary']}\n", "## Skills (add any missing on LinkedIn)"]
for cat, items in skills.items(): L.append(f"- **{cat}:** {', '.join(items)}")
L.append("\n## Achievements (newest first - paste into Honors & awards / add as a post)")
for a in achievements: L.append(f"- **{a['title']}** - {a['detail']}"+(f" ({a['year']})" if a.get("year") else ""))
L.append("\n## Experience")
for e in experience: L.append(f"- **{e['role']}**, {e['org']} - {e['period']}")
(OUT/"linkedin-update.md").write_text("\n".join(L)+"\n")
# Applicant profile for job forms
A = ["# Applicant profile - generated from data/\n",
     f"- Name: {profile['name']}", f"- Email: {profile['email']}",
     f"- Contact No.: {profile['phone_international']}", "- Gender: Male",
     f"- Location: {profile['location']}", "- Graduation Status: Graduate / Already Graduated",
     f"- Most Recent Degree: {education[0]['degree']}", f"- CGPA: {education[0]['cgpa']} out of 4.00",
     f"- Institution: {education[0]['institution']}", "- Employment Status: Employed",
     f"- Designation: {profile['title']} at Poridhi.io", "- Professional Experience: 1+ Year"]
for k,v in profile["links"].items(): A.append(f"- {k.capitalize()}: {v}")
(OUT/"applicant-profile.md").write_text("\n".join(A)+"\n")
# Resume LaTeX
env = Environment(loader=FileSystemLoader(ROOT/"templates"), trim_blocks=True, lstrip_blocks=True)
def tex(s):
    s = str(s)
    for a, b in [("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]:
        s = s.replace(a, b)
    return s
env.filters["tex"] = tex
tex = env.get_template("resume.tex.j2").render(**bundle)
(OUT/"resume.tex").write_text(tex)
print("Generated:", ", ".join(sorted(p.name for p in OUT.iterdir())))
