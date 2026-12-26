# Day 41 — Step-by-Step GitHub Upload Guide

## 1. Check Git Installation
```bash
git --version
```

## 2. Configure Your Identity (first time only)
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 3. Initialize & Commit This Project
```bash
git init
git add .
git commit -m "feat: add AI & ML Roadmap Days 35-45 complete suite"
```

## 4. Create a New Repository on GitHub
Go to https://github.com/new → create an empty repository (e.g. `ai-ml-roadmap-projects`).

## 5. Push Your Code
```bash
git branch -M main
git remote add origin https://github.com/<USERNAME>/ai-ml-roadmap-projects.git
git push -u origin main
```

## Included Bonus Files
- `.gitignore` — prevents committing `__pycache__`, `.venv`, `.env`, etc.
- `.github/workflows/ci.yml` — runs automated tests on every push to `main`!
- `setup_git.py` — checks git status and prints exact commands.
- `index.html` — interactive Git command generator UI.
