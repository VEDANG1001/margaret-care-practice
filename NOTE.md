# Margaret: care conversation practice

**Purpose:** care students practise encouraging a reluctant, fictional resident without risk to a real person.

```mermaid
flowchart LR
  A[Student voice or text] --> B[Browser speech to text] --> C[Node server] --> D[Gemini] --> C --> E[Text and browser voice]
  C --> F[Distress: stop and refer to trainer]
```

## Design choices
- **Browser speech and a small Node server:** simple and cheap; the API key stays off the web page.
- **Memory:** the whole conversation is sent on each turn.
- **Behaviour:** a 0–10 trust score, limited in code to small changes, shown on an optional meter.
- **Safety:** a phrase check plus an AI flag ends the role-play and points to a trainer.
- **Feedback:** communication, consent and dignity, with turning points.
- **Extras:** three more residents, other languages, difficulty levels, hints, checklist, report.

## Limitations
- Judges words, not tone, speed or body language.
- Distress detection can miss cases or trigger wrongly, and does not alert a trainer by itself.
- Voice support depends on the browser and device. Other languages need checking by fluent speakers.
- AI feedback is not validated and is not an assessment. No real student or resident data should be entered.

## Cost per session (estimate)
About 10 turns plus feedback, roughly 12,000 input and 1,700 output tokens on Gemini 3.5 Flash-Lite: about **US$0.01**. Hosting is extra.

## Next steps
Trainer review of wording and feedback, a larger test set, live audio for tone and pace, then a small pilot.

*Built with help from an AI coding assistant.*
