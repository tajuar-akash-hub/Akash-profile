# Akash-profile - Profile as Code

**One source of truth for Mahir Tajuar Akash's resume, portfolio and LinkedIn.**

## How it works
1. Edit ONLY the files in `data/` (profile, skills, experience, projects, achievements, education).
2. Push. The GitHub Action in `.github/workflows/build.yml` regenerates everything in `outputs/`:
   - `resume.tex` (+ compiled `resume.pdf`, build fails if it is not exactly 1 page)
   - `portfolio-data.json` for the portfolio site, then pings Netlify to redeploy (set the `NETLIFY_BUILD_HOOK` repo secret)
   - `linkedin-update.md` - a copy-paste pack, because LinkedIn has no API for editing a personal profile
   - `applicant-profile.md` - standard answers for job application forms
3. Never edit `outputs/` by hand - your changes would be overwritten.

## Run it locally
```bash
pip install pyyaml jinja2
python3 scripts/build.py
```

## Adding something new
Learned a skill? Won something? Add one line/entry in `data/skills.yaml` or
`data/achievements.yaml`, push, and resume + portfolio + LinkedIn pack all update.
Or just tell Muse "add X to my profile" - Muse edits `data/` only.

## Known gaps to close
- `templates/resume.tex.j2` is a starter template - swap in the real Overleaf .tex (keeping the placeholders) for a pixel-identical resume.
- Binary files (portfolio `images/hero.jpg`, PDFs) are not in this repo yet - upload them once via GitHub web.
- `data/profile.yaml` says Cumilla (per current resume); the old portfolio says Dhaka. Confirm one location for everywhere.
