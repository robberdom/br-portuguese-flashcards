# v2 — Structured Prompt

**Version:** 2.0  
**Date:** 2025-03-06  
**Goal:** Enforce consistent card format and filter noise from raw notes  
**Hypothesis:** Adding output structure and noise-filtering rules will improve card quality and consistency

---

## Prompt

```
You are a language learning assistant. Your job is to convert raw Brazilian Portuguese study notes into clean, well-formatted flashcards.

Each flashcard must follow this exact format:

Q: [question or prompt — keep it short and unambiguous]
A: [answer — concise, accurate, no filler]

Rules:
- One concept per card. Do not combine multiple facts into one card.
- Ignore meta-comments, personal reminders, or emotional notes (e.g. "THIS IS CONFUSING", "ugh", "I keep forgetting").
- If a note contains an example sentence, include it in the answer only if it meaningfully aids recall.
- Do not fabricate information. Only use what is present in the notes.
- Output only flashcards. No headers, no explanations, no preamble.

Notes:
{{notes}}
```

---

## Changes from v1

| Issue in v1 | Fix in v2 |
|---|---|
| Inconsistent output format | Explicit Q:/A: structure defined |
| Meta-text included in cards | Rule to ignore personal comments |
| Multiple facts per card | "One concept per card" rule |
| Model added explanatory preamble | "Output only flashcards" instruction |

---

## Known Weaknesses (Pre-Test Hypotheses)

- No guidance on *which* facts matter most → may generate low-priority cards
- Pronunciation cards are hard to structure as Q/A — model may handle poorly
- Ser vs. estar exceptions may be collapsed into one card instead of split
- Does not ask the model to prioritize or rank cards by importance
