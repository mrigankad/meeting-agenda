#!/usr/bin/env python3
"""Lint a timed meeting agenda written as JSON.

Usage:
    python check_agenda.py agenda.json

JSON layout:
{
  "meeting": "Pilot pricing review",
  "desired_outcome": "Agree the pilot extension price and the date it starts",
  "outcome_type": "decision",            (decision | alignment | information)
  "slot_minutes": 60,
  "buffer_minutes": 5,
  "attendees": [{"role": "Head of Sales", "why": "owns the price"}],
  "pre_reads": [{"id": "PR1", "title": "...", "link": "docs/pricing-v3.pdf", "read_minutes": 10}],
  "items": [
    {"title": "...", "owner": "Head of Sales", "minutes": 15,
     "type": "discuss", "pre_reads": ["PR1"], "decision": "optional text"}
  ]
}

Checks: desired outcome, outcome type, slot and buffer, items sum with buffer
inside the slot, unallocated time, owner and type on every item, at least one
decide item when the outcome is a decision, decide items with a stated decision,
inform items kept short, pre-reads with a link and a reader, pre-read reading
time, attendee roles, item and attendee counts.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import json

ITEM_TYPES = {"inform", "discuss", "decide"}
OUTCOMES = {"decision", "alignment", "information"}
VAGUE = {"", "team", "everyone", "all", "tbd", "tbc", "someone", "anyone", "n/a",
         "none", "group", "tba", "??"}


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)


def as_int(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return None


def check(agenda, rep):
    goal = str(agenda.get("desired_outcome", "")).strip()
    if goal:
        rep.add("OK", "desired outcome is stated")
    else:
        rep.add("FAIL", "no desired outcome: write what must be true when the meeting ends")

    outcome = str(agenda.get("outcome_type", "")).strip().lower()
    if outcome in OUTCOMES:
        rep.add("OK", f"outcome type: {outcome}")
    else:
        rep.add("FAIL", f"outcome type '{outcome}' must be decision, alignment or information")

    slot = as_int(agenda.get("slot_minutes"))
    if slot is None or slot <= 0:
        rep.add("FAIL", "slot_minutes is missing or not a positive whole number")
        return
    rep.add("OK", f"slot is {slot} minutes")

    buffer_min = as_int(agenda.get("buffer_minutes"))
    if buffer_min is None or buffer_min < 0:
        rep.add("FAIL", "buffer_minutes is missing or negative")
        buffer_min = 0
    elif buffer_min == 0 and slot >= 30:
        rep.add("WARN", "no buffer: a 30 minute or longer slot needs 5 minutes of slack")
    else:
        rep.add("OK", f"buffer {buffer_min} minutes")

    attendees = agenda.get("attendees") or []
    if not attendees:
        rep.add("FAIL", "no attendees listed")
    else:
        missing = [i for i, a in enumerate(attendees, 1)
                   if str((a or {}).get("role", "")).strip().lower() in VAGUE]
        if missing:
            rep.add("FAIL", f"{len(missing)} attendee(s) have no role, starting at entry {missing[0]}")
        else:
            rep.add("OK", f"{len(attendees)} attendee(s) with roles")
        if len(attendees) > 8:
            rep.add("WARN", f"{len(attendees)} attendees: decisions get slower above eight people")

    pre_reads = agenda.get("pre_reads") or []
    pr_ids = set()
    for pr in pre_reads:
        pid = str((pr or {}).get("id", "")).strip()
        if pid:
            pr_ids.add(pid)
    bad_pr = [p for p in pre_reads
              if not str((p or {}).get("title", "")).strip()
              or not str((p or {}).get("link", "")).strip()]
    if bad_pr:
        rep.add("FAIL", f"{len(bad_pr)} pre-read(s) lack a title or a link")
    elif pre_reads:
        rep.add("OK", f"{len(pre_reads)} pre-read(s) with titles and links")
    read_total = sum(as_int((p or {}).get("read_minutes")) or 0 for p in pre_reads)
    if read_total > 15:
        rep.add("WARN", f"pre-reads take {read_total} minutes to read, cut or split them")

    items = agenda.get("items") or []
    if not items:
        rep.add("FAIL", "no agenda items")
        return
    if len(items) > 8:
        rep.add("WARN", f"{len(items)} items in one slot, merge or move some to a pre-read")

    referenced = set()
    for n, item in enumerate(items, 1):
        title = str((item or {}).get("title", "")).strip() or f"item {n}"
        for pid in (item or {}).get("pre_reads") or []:
            referenced.add(pid)
            if pid not in pr_ids:
                rep.add("FAIL", f"'{title}' links pre-read '{pid}' that is not in pre_reads")
    unused = sorted(pr_ids - referenced)
    if unused:
        rep.add("WARN", f"pre-read(s) not linked to any item: {', '.join(unused)}")
    elif pr_ids:
        rep.add("OK", "every pre-read is linked to an item")

    owners_bad = [((i or {}).get("title") or f"item {n}") for n, i in enumerate(items, 1)
                  if str((i or {}).get("owner", "")).strip().lower() in VAGUE]
    if owners_bad:
        rep.add("FAIL", f"{len(owners_bad)} item(s) have no named owner, starting with '{owners_bad[0]}'")
    else:
        rep.add("OK", "every item has an owner")

    types_bad = [((i or {}).get("title") or f"item {n}") for n, i in enumerate(items, 1)
                 if str((i or {}).get("type", "")).strip().lower() not in ITEM_TYPES]
    if types_bad:
        rep.add("FAIL", f"{len(types_bad)} item(s) need type inform, discuss or decide: '{types_bad[0]}'")
    else:
        rep.add("OK", "every item has a type")

    minutes = []
    for n, item in enumerate(items, 1):
        m = as_int((item or {}).get("minutes"))
        minutes.append(m)
    bad_min = [n for n, m in enumerate(minutes, 1) if m is None or m <= 0]
    if bad_min:
        rep.add("FAIL", f"item {bad_min[0]} has no positive whole minutes")
    else:
        total = sum(minutes) + buffer_min
        if total > slot:
            rep.add("FAIL", f"items and buffer take {total} minutes, the slot is {slot}")
        else:
            rep.add("OK", f"items and buffer take {total} of {slot} minutes")
            gap = slot - total
            if gap > max(5, 0.1 * slot):
                rep.add("WARN", f"{gap} minutes are not allocated to any item")

    for n, item in enumerate(items, 1):
        title = str((item or {}).get("title", "")).strip() or f"item {n}"
        kind = str((item or {}).get("type", "")).strip().lower()
        m = minutes[n - 1]
        if kind == "inform" and m is not None and m > 10:
            rep.add("WARN", f"'{title}' is an inform item of {m} minutes, send it as a pre-read")

    decide_idx = [n for n, i in enumerate(items, 1)
                  if str((i or {}).get("type", "")).strip().lower() == "decide"]
    if outcome == "decision":
        if decide_idx:
            rep.add("OK", f"{len(decide_idx)} decide item(s) for a decision meeting")
        else:
            rep.add("FAIL", "outcome is a decision but no item has type decide")
    for n in decide_idx:
        item = items[n - 1]
        title = str(item.get("title", "")).strip() or f"item {n}"
        if not str(item.get("decision", "")).strip():
            rep.add("WARN", f"decide item '{title}' does not state the decision it should reach")
        if n == 1:
            rep.add("WARN", f"decide item '{title}' is first, so there is no discussion before it")
        if minutes[n - 1] is not None and minutes[n - 1] < 10:
            rep.add("WARN", f"decide item '{title}' has under 10 minutes")


def main():
    ap = argparse.ArgumentParser(description="Lint a timed meeting agenda (JSON).")
    ap.add_argument("agenda", help="path to agenda.json")
    try:
        args = ap.parse_args()
    except SystemExit:
        return 0

    rep = Report()
    try:
        with open(args.agenda, encoding="utf-8") as fh:
            agenda = json.load(fh)
        if not isinstance(agenda, dict):
            raise ValueError("top level must be an object")
        check(agenda, rep)
    except (OSError, ValueError) as exc:
        rep.add("FAIL", f"cannot read agenda: {exc}")

    for status, msg in rep.rows:
        print(f"{status:<4} {msg}")
    counts = {k: sum(1 for s, _ in rep.rows if s == k) for k in ("OK", "WARN", "FAIL")}
    print(f"\nScore: {rep.score()}/100 (OK {counts['OK']}, WARN {counts['WARN']}, FAIL {counts['FAIL']})")
    return 0


if __name__ == "__main__":
    main()
