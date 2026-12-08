#!/usr/bin/env python3
"""Copy a VEX IQ project file into this repository, commit it, and push it."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DESTINATION = Path("programs")


def run_git(
    *args: str, check: bool = True, capture_output: bool = False
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        text=True,
        check=check,
        capture_output=capture_output,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Add/update a VEX IQ project file, commit it, and push it to GitHub."
    )
    parser.add_argument("file", type=Path, help="Path to the downloaded project file")
    parser.add_argument(
        "--message", "-m", required=True, help="Short comment for the Git commit"
    )
    parser.add_argument(
        "--dest",
        type=Path,
        help="Destination path relative to the repository (default: programs/<filename>)",
    )
    args = parser.parse_args()

    source = args.file.expanduser().resolve()
    if not source.is_file():
        parser.error(f"file does not exist or is not a regular file: {source}")

    if not (REPO_ROOT / ".git").exists():
        print(f"Error: repository metadata not found at {REPO_ROOT}", file=sys.stderr)
        return 1

    destination = args.dest if args.dest is not None else DEFAULT_DESTINATION / source.name
    if destination.is_absolute():
        print("Error: --dest must be a repository-relative path", file=sys.stderr)
        return 2

    destination = Path(destination)
    if ".." in destination.parts or ".git" in destination.parts:
        print("Error: --dest must not escape the repository or target .git", file=sys.stderr)
        return 2

    target = (REPO_ROOT / destination).resolve()
    try:
        target.relative_to(REPO_ROOT)
    except ValueError:
        print("Error: destination must be inside the repository", file=sys.stderr)
        return 2

    target.parent.mkdir(parents=True, exist_ok=True)
    if source != target:
        shutil.copy2(source, target)

    relative_target = target.relative_to(REPO_ROOT).as_posix()
    run_git("add", "--", relative_target)

    changes = run_git("diff", "--cached", "--quiet", check=False)
    if changes.returncode == 0:
        print(f"No changes to commit for {relative_target}.")
        return 0
    if changes.returncode != 1:
        print("Error: could not check staged changes.", file=sys.stderr)
        return changes.returncode

    run_git("commit", "-m", args.message)

    branch = run_git("branch", "--show-current", check=False, capture_output=True)
    current_branch = branch.stdout.strip() if branch.returncode == 0 else ""
    if not current_branch:
        print(
            "Error: could not determine the current branch. Check that HEAD is not detached.",
            file=sys.stderr,
        )
        return 1

    run_git("push", "origin", current_branch)
    print(f"Pushed {relative_target} to origin/{current_branch}.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FileNotFoundError as error:
        print(f"Error: required command was not found: {error.filename}", file=sys.stderr)
        raise SystemExit(1)
    except subprocess.CalledProcessError as error:
        print(f"Error: command failed with exit code {error.returncode}.", file=sys.stderr)
        raise SystemExit(error.returncode)
