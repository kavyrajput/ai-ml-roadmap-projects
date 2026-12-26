"""
Day 41 - Git & GitHub Setup Checker Helper
Checks local git installation, repo status, and prints exact commands to upload
your AI/ML Roadmap projects to GitHub.
Run: python day41_github_version_control/setup_git.py
"""
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    print("=" * 60)
    print("  Day 41 — GitHub Version Control Setup Assistant")
    print("=" * 60)
    git_bin = shutil.which("git")
    if not git_bin:
        print("Git is not installed. Download from: https://git-scm.com/downloads")
        return

    ver = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()
    print(f"Found: {ver}")

    is_repo = (ROOT / ".git").exists()
    print(f"Project folder: {ROOT}")
    print(f"Git initialized: {'Yes' if is_repo else 'No'}")

    if is_repo:
        st = subprocess.run(["git", "status", "-s"], cwd=ROOT, capture_output=True, text=True)
        print("\nCurrent git status:")
        print(st.stdout.strip() or "  (Working tree clean)")
    else:
        print("\nCopy & run these commands to upload to GitHub:")
        print(f'  cd "{ROOT}"')
        print("  git init")
        print("  git add .")
        print('  git commit -m "feat: add AI & ML Roadmap Days 35-45 complete suite"')
        print("  git branch -M main")
        print("  git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git")
        print("  git push -u origin main")


if __name__ == "__main__":
    main()
