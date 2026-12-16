# Working in splay

Preserve existing work and inspect `git status --short` before editing. This is a Python package tested on Python 3.10 and 3.14.

# Working in splay

Preserve existing work and inspect `git status --short` before editing. This Python package is tested on Python 3.10 and 3.14.

## Local checks

Use the shared `local-verification` skill at `~/.agents/skills/local-verification/SKILL.md` before checks, releases, or GitHub Actions.

- Quick check with the current Python: `python3 scripts/local_ci.py --quick`
- Full check with both CI Python versions: `python3 scripts/local_ci.py`
- Local wheel: `python3 scripts/local_ci.py --release`
- Show the manual GitHub fallback: `python3 scripts/local_ci.py --hosted`

The helper fails when either CI Python version is missing. GitHub runs are manual. Do not install interpreters, dispatch, publish, or weaken checks without explicit approval.
