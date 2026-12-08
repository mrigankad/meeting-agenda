<p align="center"><img src="assets/logo.png" width="88" alt="meeting-agenda logo"></p>
<h1 align="center">meeting-agenda</h1>
<p align="center">Turns a meeting goal into a timed agenda: outcome, pre-reads, items with an owner and a type, buffer.</p>
<p align="center"><a href="https://github.com/mrigankad/meeting-agenda/releases"><img src="https://img.shields.io/github/v/release/mrigankad/meeting-agenda?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="meeting-agenda"></p>
## What it does
Turns a meeting goal into a timed agenda: desired outcome, attendees with roles, pre-reads, items each with an owner, minutes and a type (inform, discuss or decide), and a buffer that keeps the total inside the slot. Writes the agenda as a markdown page to share, and runs a checker that lints the timing, owners, types, decide items and pre-read links. Use when someone says "meeting agenda", "agenda for", "run this meeting", "timed agenda", "what should the call cover", or gives a meeting goal and a slot length.

## How it works
1. **Write the desired outcome** in one sentence that says what must be true when the meeting ends. "Agree the price option and the start date" is an outcome. "Discuss pricing" is not.
2. **Set the outcome type**: decision, alignment or information. Decision means the group must pick something. Alignment means everyone leaves with the same view. Information means nothing needs choosing.
3. **List attendees with roles and reasons.** Keep the list to the people who make, approve or must hear the decision. Use `references/roles-and-prereads.md`.
4. **Gather pre-reads.** Each pre-read has an id, a title, a link or path, and a reading time. Keep the total reading time under 15 minutes.
5. **Draft the items in order.** Start with a short inform item if context is needed. Put discuss items next. Put the decide item after the discussion it depends on, never first. End with actions and owners.
6. **Time each item.** Use the slot table in `references/timing-and-types.md`. Keep inform items to 10 minutes or fewer. Give each decide item at least 10 minutes.
7. **Add a buffer** of 5 minutes for a slot of 30 minutes or longer. Items plus buffer must fit inside the slot.
8. **Write the agenda file** as `agenda.json` using the schema in `references/agenda-template.md`. Then run `python -I scripts/check_agenda.py agenda.json`. Fix every FAIL. Decide each WARN and write down why you kept it. Run again until there are no FAILs and the score is at least 90.
9. **Render the markdown view** from the JSON for sharing: the desired outcome first, then the attendee list, the pre-reads with links, the timed items table, and the decision each decide item should reach. Keep the table rows at 32 to 40 px in any slide or page view.
10. **Return the agenda** with the checker output and the timing total.

## Install
```sh
git clone https://github.com/mrigankad/meeting-agenda ~/.claude/skills/meeting-agenda
```
Restart Claude Code, then ask for it by name or run `/meeting-agenda`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_agenda.py scripts/examples/agenda.bad.json
```

## The rules (16)
| # | Rule |
|---|---|
| 1 | State the outcome before the topics |
| 2 | Match the outcome type to the items |
| 3 | Every item has one owner |
| 4 | Three types, used exactly |
| 5 | Decide items state the decision |
| 6 | Decide items are not first |
| 7 | Minutes add up |
| 8 | Keep a buffer |
| 9 | Inform items go in a pre-read |
| 10 | Every pre-read has a link and a reader |
| 11 | Reading time counts |
| 12 | Attendees have a reason |
| 13 | Eight people is the limit |
| 14 | Limit the number of items |
| 15 | Actions close the meeting |
| 16 | The shape of the markdown view |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/agenda-template.md` | agenda template |
| `references/roles-and-prereads.md` | roles and prereads |
| `references/timing-and-types.md` | timing and types |
| `scripts/check_agenda.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
