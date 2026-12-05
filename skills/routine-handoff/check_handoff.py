#!/usr/bin/env python3
"""Run the four routine-handoff outcomes in a local work/ folder. Relative paths only; sends nothing."""
from __future__ import annotations
import json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXAMPLE = ROOT / "examples"
WORK = ROOT / "work"

def _read(p): return p.read_text(encoding="utf-8").strip()
def _write(p, t):
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8")
def _jw(p, d): _write(p, json.dumps(d, indent=2) + "\n")
def _jr(p): return json.loads(p.read_text(encoding="utf-8"))

def _log(case, name, result, summary):
    log = case / "log" / "runs.log"; log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as fh: fh.write(f"{name}\t{result}\t{summary}\n")

def prepare(name, signal):
    case = WORK / "cases" / name
    if case.exists(): shutil.rmtree(case)
    _jw(case / "state" / "watch.json", {"signal": signal})
    (case / "outbox").mkdir(parents=True); (case / "log").mkdir(parents=True)
    return case

def run_watch(case, current):
    last = _jr(case / "state" / "watch.json")["signal"]
    if current == last:
        _log(case, "tracking", "no-change", "signal equals stored state"); return "nochange"
    _jw(case / "state" / "watch.json", {"signal": current})
    _log(case, "tracking", "changed", f"signal {last} -> {current}")
    _write(case / "outbox" / "handoff.txt", f"Tracking routine changed: {last} -> {current}. Owner agent decides whether to tell the owner.\n")
    return "changed"

def run_scheduled(case, text):
    _log(case, "scheduled", "produced", "wrote result on schedule")
    _write(case / "outbox" / "digest.txt", text + "\n")
    _write(case / "outbox" / "handoff.txt", "Scheduled output written; please pass it on.\n")
    return "produced"

def run_fail_twice(case):
    attempts = 0
    for _ in range(5):
        attempts += 1
        if attempts >= 2:
            _log(case, "fragile", "failed", "same operation failed twice; stopped")
            _write(case / "outbox" / "dispatcher.txt", "Same operation failed twice; stopped. Dispatcher decides whether to retry.\n")
            return attempts
    raise AssertionError("did not stop at the second failure")

def outbox(case): return sorted(p.name for p in (case / "outbox").iterdir())

def main():
    if WORK.exists(): shutil.rmtree(WORK)
    WORK.mkdir()
    last = _jr(EXAMPLE / "last-state.json")["signal"]
    same = _read(EXAMPLE / "signal-no-change.txt"); changed = _read(EXAMPLE / "signal-changed.txt")
    res = []
    c1 = prepare("nochange", last); o = run_watch(c1, same)
    res.append(("no change sends nothing", o == "nochange" and "no-change" in _read(c1/"log"/"runs.log") and outbox(c1) == [], f"outcome={o} outbox={outbox(c1) or 'empty'}"))
    c2 = prepare("changed", last); o = run_watch(c2, changed)
    new = _jr(c2/"state"/"watch.json")["signal"]
    res.append(("change writes a handoff note", o == "changed" and new == changed and (c2/"outbox"/"handoff.txt").is_file(), f"outcome={o} new_signal={new}"))
    c3 = prepare("scheduled", last); o = run_scheduled(c3, "Summary similar to last time, still written on schedule.")
    res.append(("scheduled output is always written", o == "produced" and (c3/"outbox"/"digest.txt").is_file() and (c3/"outbox"/"handoff.txt").is_file(), f"outcome={o} outbox={outbox(c3)}"))
    c4 = prepare("failstop", last); a = run_fail_twice(c4)
    res.append(("second consecutive failure stops", a == 2 and (c4/"outbox"/"dispatcher.txt").is_file() and not (c4/"outbox"/"handoff.txt").exists(), f"attempts={a} outbox={outbox(c4)}"))
    p = sum(1 for _, ok, _ in res if ok)
    for name, ok, d in res: print(f"{'PASS' if ok else 'FAIL'}  {name}  ({d})")
    print(f"{p} passed / {len(res)-p} failed")
    return 0 if p == len(res) else 1

if __name__ == "__main__":
    sys.exit(main())
