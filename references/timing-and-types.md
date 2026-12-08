# Timing and item types

Use this file to size items and pick types. The checker uses the same numbers as its warnings.

## Slot length and item count

| Slot | Buffer | Items that fit | Typical shape |
|---|---|---|---|
| 15 min | 0 | 2 to 3 | one discuss, one decide, actions |
| 30 min | 5 | 3 to 4 | one inform, one discuss, one decide, actions |
| 45 min | 5 | 4 to 5 | inform, two discuss, decide, actions |
| 60 min | 5 | 5 to 7 | inform, two or three discuss, decide, actions |
| 90 min | 10 | 6 to 8 | two informs, three discuss, decide, actions |

Above eight items, the checker warns. Above 90 minutes, split the meeting, because attention drops and decisions go to the person who speaks last.

## Item types

**Inform.** The owner shares a fact the group needs. No vote, no options. Questions are allowed, debate is not. Keep it to 10 minutes or fewer, and send longer material as a pre-read.

**Discuss.** The group works through options, risks or trade-offs. No decision is taken. Each discuss item ends with a note of what is still open, which feeds the decide item.

**Decide.** The group picks one option. The item states the options and the decision it should reach. It gets at least 10 minutes, and it comes after the discussion it depends on.

Two common mistakes:
- A "discuss" item that the group treats as a decision. Name the decision in the next decide item, so the room knows where the vote is.
- A "decide" item with no options written in advance. The room will spend the time generating options. Put the options in the pre-read.

## Timing a decision

A decision item of 20 minutes works like this:
- 2 minutes: the owner states the choice and the options.
- 10 minutes: questions and the strongest objection to each option.
- 5 minutes: the owner summarises what has been said.
- 3 minutes: the decision is taken and read back.

If the decision is not clear after 20 minutes, the owner makes the call they were given, or names a single person who will make it by a stated date. Do not run the item over.

## Handling overrun

The buffer absorbs the first overrun. When the buffer is gone:
1. The chair checks the remaining items against the outcome.
2. Any inform item not yet started goes to a note.
3. Any discuss item not needed for the decision is cut.
4. The decide item keeps its time. The actions item keeps 5 minutes, even if it is shortened to the names and dates.

Write the cut items at the top of the notes, with the owner, so they are not lost.

## Time zones and dates

Put the slot in one time zone, in the invite. If attendees span zones, show the slot in the chair's zone and the local zone for the largest group. Calendar dates and times are not part of the checker. Keep them in the invite, not the agenda file.

## Start offsets

The markdown table shows a start offset in minutes from the top of the slot. Compute each offset from the item minutes above it, so a reader sees where the decide item begins.

```
offset(n) = sum of minutes for items 1 to n-1
```

For the sample: items are 5, 15, 10, 20, 5. Offsets are 0, 5, 20, 30, 50. The buffer starts at 55.
