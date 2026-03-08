# v1 — Basic Prompt

**Version:** 1.0  
**Date:** 2025-03-01  
**Goal:** Convert raw study notes into flashcards  
**Hypothesis:** A simple, direct instruction should produce usable flashcards

---

## Prompt

```
Convert the following study notes into flashcards.

Notes:
{{notes}}
```

---

## Rationale

Start with the simplest possible prompt as a baseline. No formatting constraints, no examples, no role assignment. This establishes a floor to measure improvement against.

---

## Known Weaknesses (Pre-Test Hypotheses)

- No output format specified → model may choose inconsistent structures
- No guidance on granularity → may produce overly long or vague cards
- No handling of "messy" input (typos, informal tone, mixed structure)
- No instruction to handle exceptions or notes-to-self within the source text
- May include meta-text like "THIS IS CONFUSING" verbatim on cards
