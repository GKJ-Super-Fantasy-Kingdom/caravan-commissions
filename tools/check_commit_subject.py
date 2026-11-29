"""Validate PR titles and proposed Git commit subjects using the SFK v0.5.0 format."""
import argparse
from pathlib import Path
import re
import subprocess
import sys


TYPES = "feat fix docs test refactor perf build ci chore style revert".split()
SUBJECT = re.compile(rf"(?:{'|'.join(TYPES)})(?:\([\w./-]+\))?!?: [^\s][^\r\n]*")
AUTOSQUASH = ("fixup!", "squash!", "amend!")


def merge_in_progress():
    marker = subprocess.check_output(["git", "rev-parse", "--git-path", "MERGE_HEAD"], text=True)
    return Path(marker.strip()).is_file()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("subject", "message-file"))
    parser.add_argument("value", help="PR title, or the file supplied by Git's commit-msg hook")
    args = parser.parse_args()

    subject = args.value
    if args.mode == "message-file":
        try:
            subject = Path(args.value).read_text(encoding="utf-8").partition("\n")[0]
            if subject.startswith("Merge ") and subject[6:].strip() and merge_in_progress():
                return 0
        except (OSError, UnicodeError, subprocess.CalledProcessError) as error:
            print(f"Could not check the Git commit message: {error}", file=sys.stderr)
            return 2
        prefix, _, target = subject.partition(" ")
        if prefix in AUTOSQUASH:
            subject = target

    if SUBJECT.fullmatch(subject):
        print("Subject passes the SFK Conventional Commits check.")
        return 0
    print("Use a lowercase Conventional Commit subject such as 'fix(camps): restore upgrade costs'.",
          file=sys.stderr)
    print(f"Allowed types: {', '.join(TYPES)}.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
