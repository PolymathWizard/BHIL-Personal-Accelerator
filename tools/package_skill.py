#!/usr/bin/env python3
"""Package the skill folder for upload.

    python3 tools/package_skill.py           write dist/personal-accelerator.zip and .skill
    python3 tools/package_skill.py --check   fail if the packaged files are out of date

The archive is deterministic (sorted entries, fixed timestamps), so the same
skill folder always produces the same bytes and CI can tell when someone
forgot to repackage. The folder sits at the top level of the archive, which is
the layout the upload screen expects. Stdlib only.
"""
import io
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "personal-accelerator"
SRC = os.path.join(ROOT, "skills", NAME)
TARGETS = [os.path.join(ROOT, "dist", f"{NAME}.zip"), os.path.join(ROOT, "dist", f"{NAME}.skill")]
STAMP = (2026, 1, 1, 0, 0, 0)


def build_bytes():
    buf = io.BytesIO()
    entries = []
    for base, dirs, files in os.walk(SRC):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for name in sorted(files):
            if name.endswith(".pyc") or name == ".DS_Store":
                continue
            full = os.path.join(base, name)
            entries.append((os.path.relpath(full, os.path.dirname(SRC)).replace(os.sep, "/"), full))
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for arc, full in sorted(entries):
            info = zipfile.ZipInfo(arc, date_time=STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(full, "rb") as fh:
                zf.writestr(info, fh.read())
    return buf.getvalue(), len(entries)


def main(argv=None):
    check = "--check" in (argv or sys.argv[1:])
    data, count = build_bytes()
    stale = []
    for target in TARGETS:
        current = None
        if os.path.exists(target):
            with open(target, "rb") as fh:
                current = fh.read()
        if current == data:
            continue
        if check:
            stale.append(os.path.relpath(target, ROOT))
        else:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as fh:
                fh.write(data)
            print(f"wrote {os.path.relpath(target, ROOT)} ({count} files, {len(data)} bytes)")
    if check:
        for rel in stale:
            print(f"STALE: {rel}")
        print(f"PACKAGE GATE: {'FAIL' if stale else 'PASS'}")
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
