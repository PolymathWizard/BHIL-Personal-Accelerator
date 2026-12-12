#!/usr/bin/env python3
"""One front door for the BHIL Personal Accelerator analysis tools.

    python3 accelerate.py place --interview        where am I starting from?
    python3 accelerate.py timelog my-log.csv --out my-tasks.csv
    python3 accelerate.py folders ~/Documents/Work what do I keep remaking?
    python3 accelerate.py chats conversations.json what do I keep asking for?
    python3 accelerate.py score my-tasks.csv       rank my tasks
    python3 accelerate.py check my-package.md      check a finished package
    python3 accelerate.py resources --level beginner --free

Each command runs the matching script in skills/personal-accelerator/scripts.
Add --help after any command for its options. Stdlib only. No network.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "skills", "personal-accelerator", "scripts")
COMMANDS = {
    "place": ("placement", "Place yourself on the four-level ladder"),
    "timelog": ("timelog", "Turn a time log into a draft task inventory"),
    "folders": ("folders", "Find documents you keep remaking (names and dates only)"),
    "chats": ("chats", "Find topics and requests you repeat in a chat export"),
    "score": ("score", "Score and rank a task inventory"),
    "check": ("check_package", "Check a finished implementation package"),
    "resources": ("resources", "Find a course or guide for your level and your biggest gap"),
}


def usage():
    print("BHIL Personal Accelerator\n\nCommands:")
    for name, (_mod, text) in COMMANDS.items():
        print(f"  {name:<8} {text}")
    print("\nExample: python3 accelerate.py score examples/maya-tasks.csv")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        usage()
        return 0
    if args[0] not in COMMANDS:
        print(f"Unknown command: {args[0]}\n", file=sys.stderr)
        usage()
        return 2
    sys.path.insert(0, SCRIPTS)
    module = importlib.import_module(COMMANDS[args[0]][0])
    sys.argv = [f"accelerate.py {args[0]}"] + args[1:]
    return module.main(args[1:])


if __name__ == "__main__":
    sys.exit(main())
