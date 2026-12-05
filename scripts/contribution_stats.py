#!/usr/bin/env python3
"""Per-repo commit and line statistics from git history (read-only).

Usage: python3 contribution_stats.py <dir with one clone per subfolder>
Counts non-merge commits across all branches, UTC dates, and gross lines
added/deleted in source-type files (lockfiles, vendored/build dirs and
data formats excluded).
"""
import collections, datetime as D, os, re, subprocess, sys

EXCL = re.compile(r"(^|/)(node_modules|dist|build|vendor|\.next)/|package-lock\.json$|pnpm-lock\.yaml$|yarn\.lock$|\.min\.(js|css)$|\.map$|\.svg$|\.jsonl?$|\.csv$")
CODE = re.compile(r"\.(ts|tsx|js|jsx|mjs|py|html|css|sh|sql)$")

def git(path, *args):
    return subprocess.run(["git", "-C", path, *args], capture_output=True, text=True, errors="replace").stdout

def main(root):
    total = 0
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if not os.path.isdir(os.path.join(path, ".git")): continue
        rows = [l.split("|") for l in git(path, "log", "--all", "--no-merges", "--format=%H|%at").splitlines() if l]
        days = collections.Counter(D.datetime.fromtimestamp(int(t), D.timezone.utc).strftime("%Y-%m-%d") for _, t in rows)
        add = dele = 0
        for l in git(path, "log", "--all", "--no-merges", "--numstat", "--format=format:@@COMMIT").splitlines():
            if l == "@@COMMIT" or "\t" not in l: continue
            a, d, f = l.split("\t", 2)
            if a == "-" or EXCL.search(f) or not CODE.search(f): continue
            add += int(a); dele += int(d)
        total += len(rows)
        print(f"{name:28} commits={len(rows):5} active_days={len(days):3} "
              f"{min(days, default='-')}..{max(days, default='-')} code_added={add} code_deleted={dele}")
    print("TOTAL commits", total)

if __name__ == "__main__":
    main(sys.argv[1])
