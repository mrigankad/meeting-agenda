---
name: meeting-agenda
description: |
  Turns a meeting goal into a timed agenda: desired outcome, attendees with roles, pre-reads, items each with an owner, minutes and a type (inform, discuss or decide), and a buffer that keeps the total inside the slot.
  Writes the agenda as a markdown page to share, and runs a checker that lints the timing, owners, types, decide items and pre-read links.
  Use when someone says "meeting agenda", "agenda for", "run this meeting", "timed agenda", "what should the call cover", or gives a meeting goal and a slot length.
metadata:
  version: "1.0.0"
---

# Meeting agenda

## Why it exists
Most agendas are a list of topics with no times, no owners and no outcome. The meeting then runs out of time on the item that mattered, and the decision moves to a follow-up that nobody schedules. An agenda that states the outcome first, gives each item a minute count and an owner, marks which items are for deciding, and keeps some time in reserve makes the meeting end with the thing decided.

Two things separate a usable agenda from a list of topics:
- **Time that adds up.** Items plus buffer fit inside the slot, with the minutes written down, so the chair can cut the right item when the call runs long.
- **Decisions that are named.** A decision meeting has at least one item typed decide, and that item says what it will decide.

## Working rules
- The agenda serves the outcome. If the goal is information only, say so and do not force a decision item.
- Ask at most three questions before drafting: the desired outcome, the slot length, and who must be in the room. Otherwise draft with stated assumptions.
- Every attendee has a role, not a name alone, and a reason they are there. Roles stay right when people change.
- Every item has one owner. Owner is a role or a named person who runs that item. "Team" is not an owner.
- Item type is one of three words: inform (share, no discussion), discuss (talk, no decision), decide (the group picks an option).
- Pre-reads go out before the meeting and are linked from the item they support. Nothing that can be read in advance is read aloud.
- Plain words. No em or en dashes in the agenda text.
- Minutes are counted from the start of the slot, not from a clock time. Clock times belong in the invite, so the agenda still works when the start moves.
- A decision is recorded the moment it is taken. The chair reads it back before moving to the next item, and the note-taker writes it down with the owner.
- The agenda is sent with the pre-reads, not after them. A reader who opens the invite should see the outcome without opening anything else.
- Invite only the people who must act or decide. Others get the notes, which can be written from the same JSON.
- Items with the same owner in a row are a warning sign. Check whether they can be merged into one item.

## How to work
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

## Output spec
- `agenda.json` with the fields in `references/agenda-template.md`: meeting, desired_outcome, outcome_type, slot_minutes, buffer_minutes, attendees, pre_reads, items.
- A markdown view with these sections in order: Outcome, Attendees, Pre-reads, Agenda (timed table with start offset, item, owner, minutes, type), Decisions to be made, Actions to capture.
- Checker output: score and any WARN kept, with one sentence each on why.

## Worked example
Input: "pilot extension pricing review, 60 minutes, decide the price option and start date, four people."

Outcome: agree the extension price option and the start date, so the pilot sites hear by Friday. Outcome type: decision.

| Start | Min | Item | Owner | Type | Pre-read |
|---|---|---|---|---|---|
| 0 | 5 | Pilot results and open issues | Head of Customer Success | inform | PR1 |
| 5 | 15 | Compare the three price options | Head of Sales | discuss | PR2 |
| 20 | 10 | Effect on list price for other accounts | Finance lead | discuss | PR2 |
| 30 | 20 | Choose the option and the start date | Head of Sales | decide | none |
| 50 | 5 | Actions, owners, note to pilot sites | Head of Customer Success | discuss | none |
| 55 | 5 | Buffer | chair | none | none |

Items total 55, buffer 5, slot 60. The full file is `scripts/examples/agenda.sample.json`. It scores 100. The bad sample in the same folder scores below 35: no outcome, no owners, an unknown type, a missing pre-read and a timing overrun.

## 1. State the outcome before the topics
Before: "Agenda: pricing, roadmap, hiring."
After: "Desired outcome: agree the extension price option and start date, so pilot sites hear by Friday."
If the outcome cannot be written in one sentence, the meeting is not ready to be called.

## 2. Match the outcome type to the items
Before: a decision meeting with five discuss items and no decide item.
After: a decision meeting with one decide item that names the decision, placed after two discuss items.
The checker fails a decision outcome with no decide item.

## 3. Every item has one owner
Before: "Owner: team."
After: "Owner: Head of Sales (runs the price comparison and calls the vote)."
Owners are roles. A name can be added in brackets if the role is held by one person.

## 4. Three types, used exactly
Before: "Pricing (discussion)." (no type the checker recognises, and the reader cannot tell if a vote is expected)
After: "Compare the three price options, discuss." and "Choose the option and start date, decide."
Inform items share facts and take no discussion time beyond questions.

## 5. Decide items state the decision
Before: "Decide pricing."
After: "Decision: one of options A, B or C, with a start date no later than the next billing cycle."
A decide item with no stated decision is a WARN, because the room will debate the topic instead of the choice.

## 6. Decide items are not first
A decision needs discussion before it. Put the decide item after the discuss items it depends on. The checker warns when a decide item is first.

## 7. Minutes add up
Before: five items with no minutes, or minutes that sum to 70 in a 60 minute slot.
After: items of 5, 15, 10, 20 and 5 minutes, plus a 5 minute buffer, for 60 minutes exactly.
Items plus buffer over the slot is a FAIL. Unallocated time over 10 percent of the slot is a WARN.

## 8. Keep a buffer
A 30 minute or longer slot needs a buffer. The buffer absorbs the item that runs over. Without it, the last item gets cut, and the last item is usually the actions.

## 9. Inform items go in a pre-read
An inform item of more than 10 minutes is a presentation. Send it as a pre-read with a link, and keep the call for the discussion.

## 10. Every pre-read has a link and a reader
Before: "Read the deck." (no link, no item it supports)
After: `{"id": "PR2", "title": "Price options sheet, version 3", "link": "pricing/options-v3.xlsx", "read_minutes": 7}` linked from the discuss item it supports.
A pre-read with no link is a FAIL. A pre-read no item uses is a WARN, because nobody will know why it was sent.

## 11. Reading time counts
Pre-reads totalling more than 15 minutes will not be read. Cut them to the two that matter, or split the meeting.

## 12. Attendees have a reason
Before: "Head of Sales, Finance, Product, Ops, Legal, CS, Marketing."
After: "Head of Sales (owns the price), Finance lead (checks margin), Head of Customer Success (knows pilot usage)."
Remove anyone who is in the room only to be informed. Send them the notes.

## 13. Eight people is the limit
Above eight people, decisions get slower and the chair spends the time on turn-taking. The checker warns above eight attendees.

## 14. Limit the number of items
Eight items or fewer in one slot. More than eight means the agenda is a list of tasks. Merge items or move the inform items to pre-reads.

## 15. Actions close the meeting
The last item is always actions and owners. It takes 5 minutes, and it writes the next step with a date.

## 16. The shape of the markdown view
Outcome first, then attendees, pre-reads, the timed table, the decisions, then actions. Anyone who reads only the top of the page should know what the meeting is for and what it must decide.

## When not to act
- The meeting is a one-to-one check-in with no outcome. A short list of topics is enough. Say so and do not add a decision item.
- The user wants the minutes of a meeting that already happened. Use the minutes writer skill, not this one.
- The slot length or attendee list is unknown and the user will not provide it. Ask once, then stop.
- The meeting is with a regulator or a client who has a fixed agenda. Use their agenda and check only the timing.
- The meeting is a standing ritual with a template the team already uses. Keep the template and run only the timing check on it.
- The request is to plan a multi-day workshop. Build one agenda per session, using this skill for each.

## What to return
- The `agenda.json` path, or the agenda inline as JSON.
- The markdown view, if the user asked for something to share.
- The checker score, for example "Score: 96/100", and each WARN kept with one sentence on why.
- The timing total: items, buffer and slot.
- One line naming the decide item and the decision it should reach.
- A line on any attendee moved to notes only, so the reader knows why they were not invited.
- The invite text: one paragraph with the outcome, the slot and the pre-read links, ready to paste into the calendar.

## References
- `references/agenda-template.md`: the JSON schema the checker reads, the markdown view layout, and a filled example.
- `references/timing-and-types.md`: slot-length tables, item types, how to time a decision, and how to handle overrun.
- `references/roles-and-prereads.md`: how to pick attendees by role, how to write a pre-read that gets read, and when to send notes instead of inviting someone.
- `scripts/check_agenda.py`: dependency-free checker for `agenda.json`. Run `python -I scripts/check_agenda.py agenda.json`. Samples are in `scripts/examples/`.
