# Agenda template

The checker reads `agenda.json`. The markdown view is rendered from the JSON for sharing, so the two never disagree.

## JSON schema

```json
{
  "meeting": "string, the name people will see in the invite",
  "desired_outcome": "string, one sentence: what must be true at the end",
  "outcome_type": "decision | alignment | information",
  "slot_minutes": 60,
  "buffer_minutes": 5,
  "attendees": [
    {"role": "Head of Sales", "why": "owns the price"}
  ],
  "pre_reads": [
    {"id": "PR1", "title": "Pilot results, week 8", "link": "pilot/week8-results.pdf", "read_minutes": 8}
  ],
  "items": [
    {
      "title": "Compare the three price options",
      "owner": "Head of Sales",
      "minutes": 15,
      "type": "inform | discuss | decide",
      "pre_reads": ["PR2"],
      "decision": "required for decide items, the choice the group should reach"
    }
  ]
}
```

Field rules the checker applies:
- `desired_outcome` must not be empty.
- `outcome_type` must be one of the three values.
- `slot_minutes` is a positive whole number. `buffer_minutes` is zero or more.
- `attendees[].role` must not be empty or vague. Vague values are `team`, `everyone`, `all`, `tbd`, `someone`, `none` and similar.
- `pre_reads[].id`, `title` and `link` are required. `read_minutes` is optional but counted.
- Each `items[].pre_reads` id must exist in `pre_reads`.
- `items[].owner` follows the same vague-value rule as attendees.
- `items[].type` must be `inform`, `discuss` or `decide`.
- `items[].minutes` is a positive whole number.

## Markdown view

Render the view in this order. Keep it to one page.

```markdown
# Pilot extension pricing review

**Outcome.** Agree the extension price option and the start date, so the pilot sites hear by Friday.
**Type.** Decision. **Slot.** 60 minutes, with a 5 minute buffer.

## Attendees
- Head of Sales: owns the price and the customer conversation
- Finance lead: checks margin on each option
- Head of Customer Success: knows what the pilot sites have used

## Pre-reads
- PR1, Pilot results, week 8 (pilot/week8-results.pdf), about 8 minutes
- PR2, Price options sheet, version 3 (pricing/options-v3.xlsx), about 7 minutes

## Agenda
| Start | Min | Item | Owner | Type | Pre-read |
|---|---|---|---|---|---|
| 0 | 5 | Pilot results and open issues | Head of Customer Success | inform | PR1 |
| 5 | 15 | Compare the three price options | Head of Sales | discuss | PR2 |
| 20 | 10 | Effect on list price for other accounts | Finance lead | discuss | PR2 |
| 30 | 20 | Choose the option and start date | Head of Sales | decide | |
| 50 | 5 | Actions, owners, note to pilot sites | Head of Customer Success | discuss | |
| 55 | 5 | Buffer | chair | | |

## Decisions to be made
- Choose the extension price option and start date: one of options A, B or C, with a start date no later than the next billing cycle.

## Actions to capture
Owner, action, date. Filled in during the last item.
```

## Worked example

The JSON for the table above is `scripts/examples/agenda.sample.json`. It has the same meeting, four attendees, two pre-reads and five items. The checker reports:

```
Score: 100/100 (OK 11, WARN 0, FAIL 0)
```

## Minimal skeleton

Use this when the user gives only a goal and a slot:

```json
{
  "meeting": "",
  "desired_outcome": "",
  "outcome_type": "information",
  "slot_minutes": 30,
  "buffer_minutes": 5,
  "attendees": [],
  "pre_reads": [],
  "items": [
    {"title": "Actions and owners", "owner": "", "minutes": 5, "type": "discuss"}
  ]
}
```

Fill the blanks before the check. An empty owner or outcome is a FAIL on purpose.
