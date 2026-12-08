# Roles and pre-reads

Use this file to pick attendees and write pre-reads that get read.

## Picking attendees

Ask three questions for each person:
1. Do they make, approve or unblock the decision?
2. Do they hold information the decision needs, and not available in a pre-read?
3. Will they be harmed if they only hear the outcome afterwards?

A yes to any of these means invite. A no to all three means send the notes.

## Roles, not names

Write the role, then the reason. Roles stay right when people change, and the reader can see why the role is in the room.

| Role | Why they are there |
|---|---|
| Head of Sales | owns the price and the customer conversation |
| Finance lead | checks margin on each option |
| Head of Customer Success | knows what the pilot sites have used |
| Product lead | confirms what the extension includes |
| Security reviewer | signs off any change to data access |
| Operations manager | owns the schedule the change will affect |

Avoid these as attendees: "team", "everyone", "stakeholders", "all leads". They describe a group, not a person who can act. The checker fails an attendee with a vague role.

## The chair and the note-taker

Every meeting has one chair. The chair keeps time, calls the decision and closes it. Name the chair in the invite. The chair is usually the owner of the decide item.

The note-taker can be the chair's assistant or a rotating member. Name them in the invite, and send notes within a stated time, such as the same day.

## Pre-reads

A pre-read is read only if three things are true:
1. It is short. Eight minutes is a good reading time. Fifteen minutes in total for all pre-reads is the ceiling.
2. It is linked from the item it supports. The reader sees why it matters.
3. It says what to look for. Put one line at the top: "Read the options table on page 2. We will choose one of A, B or C."

Pre-read entry in the JSON:

```json
{"id": "PR2", "title": "Price options sheet, version 3", "link": "pricing/options-v3.xlsx", "read_minutes": 7}
```

The link can be a path, a URL or a document id. It must be something the attendee can open without asking.

## Pre-reads that do not work

- A deck of 30 slides with no summary. Send the summary and the appendix.
- A link to a folder. Link the file.
- A document sent after the meeting starts. The checker cannot see when it was sent, so send it at least a working day ahead, and write the date in the invite.
- A pre-read that no item uses. Either link it to the item it supports or drop it.

## Sending notes instead of inviting

When someone needs to know the outcome but not take part, send them the notes. The notes have three parts: the decision, the reason in one line, and the actions with owners. Send them within the same working day.

## Declining a meeting

If the desired outcome is information only, and the content can be sent as a pre-read, say so to the organiser and offer a pre-read with a 10 minute question window. This is often better than a meeting.
