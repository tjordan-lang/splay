#!/usr/bin/env python3
import argparse, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def run(argv):
    print("\n$ " + " ".join(argv), flush=True)
    result = subprocess.run(argv, cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)

def ci_interpreters():
    return [(name, path) for name in ("python3.10", "python3.14") for path in [shutil.which(name)] if path]

def main():
    parser = argparse.ArgumentParser(description="Local-first CI for splay")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--quick", action="store_true")
    group.add_argument("--release", action="store_true")
    group.add_argument("--hosted", action="store_true")
    args = parser.parse_args()
    if args.hosted:
        print("Hosted fallback is opt-in and not executed.")
        print("test.yml is workflow_dispatch-only and runs Python 3.10 and 3.14. Request an authorized manual run only when local verification cannot cover the gap.")
        return
    found = ci_interpreters()
    if args.quick:
        pythons = [("current", sys.executable)]
    else:
        if len(found) < 2:
            installed = {name for name, _ in found}
            missing = [name for name in ("python3.10", "python3.14") if name not in installed]
            print(f"Coverage gap: missing CI Python version(s): {', '.join(missing)}. No interpreters were installed.", flush=True)
            raise SystemExit(2)
        pythons = found
    for name, python in pythons:
        print(f"[{name}]", flush=True)
        run([python, "-m", "unittest", "-v"])
    if args.release:
        run([pythons[0][1], "-m", "pip", "wheel", ".", "--no-deps", "--no-build-isolation", "-w", "dist/local-release"])

if __name__ == "__main__":
    main()
