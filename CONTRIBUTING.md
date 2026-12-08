# Contributing

## Adding a check
1. Add the check in `check(agenda, rep)` in `scripts/check_agenda.py`. Each check adds one or more rows with status OK, WARN or FAIL.
2. Add the field to the schema in `references/agenda-template.md`.
3. Add a numbered rule to `SKILL.md` if the check changes how an agenda is written.

## Changing a threshold
The thresholds are: buffer of 5 minutes for slots of 30 minutes or longer, unallocated time above the larger of 5 minutes or 10 percent of the slot, 15 minutes of total pre-read reading time, 10 minutes for inform items and for decide items, eight attendees and eight items. Change them in one place and update `references/timing-and-types.md` to match.

## Testing the checker
```sh
python -I scripts/check_agenda.py scripts/examples/agenda.sample.json
python -I scripts/check_agenda.py scripts/examples/agenda.bad.json
```

The sample must score 100. The bad sample must score below 40.

## Samples
Sample meetings are invented. Keep names of real people, companies and clients out of `scripts/examples/`.

## Style
Plain words. No em or en dashes. Examples use roles, not personal names.
