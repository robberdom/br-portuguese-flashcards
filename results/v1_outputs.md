# v1 Output — Basic Prompt Results

**Prompt version:** v1_basic_prompt.md  
**Input:** dataset/sample_notes.txt  
**Model:** gpt-4o  
**Date:** 2025-03-01

---

## Raw Output

Here are some flashcards based on your study notes:

**Greetings:**
- Q: What does "oi" mean?  
  A: Hi (casual)
- Q: What does "olá" mean?  
  A: Hello (formal-ish)
- Q: What does "tudo bem?" mean?  
  A: "Everything good?" — a common greeting. Response: tudo bom or tudo ótimo.

**Ser vs. Estar:**
- Q: What is the difference between ser and estar?  
  A: Both mean "to be." Ser is for permanent things like nationality and identity. Estar is for temporary states. But estar is also used for location even if it's permanent, e.g. "O banco está na rua principal."

**Numbers:**
- Q: How do you say 1, 2, 3 in Portuguese?  
  A: um/uma, dois/duas, três

**Verbs:**
- Q: What are some common verbs in the eu form?  
  A: falar → eu falo, comer → eu como, ir → eu vou (irregular), ter → eu tenho (irregular), querer → eu quero, poder → eu posso, fazer → eu faço

**Food:**
- Q: How do you say bread, rice, and beans in Portuguese?  
  A: pão, arroz, feijão

**Pronunciation:**
- Q: How is "ã/ão" pronounced?  
  A: It's a nasal sound with no English equivalent. "Não" sounds like "nowng."

**Phrases:**
- Q: How do you say "I don't understand" in Portuguese?  
  A: Não entendo

---

## Issues Observed

| # | Issue | Severity |
|---|---|---|
| 1 | Cards bundle multiple items (e.g. "1, 2, 3 in one card"; all verbs in one card) | High |
| 2 | Ser/estar exception collapsed into one card — learner can't isolate the rule vs. the exception | High |
| 3 | Model added headers and intro text ("Here are some flashcards...") not requested | Medium |
| 4 | Inconsistent Q/A formatting — some use bold, some use bullet indentation | Medium |
| 5 | Food card only covers 3 of 9 vocab items from notes — incomplete | Medium |
| 6 | No pronunciation cards for lh, nh, r, x patterns — model under-extracted | Medium |
| 7 | Numbers card is too broad — "100 = cem vs. cento" distinction lost | High |
| 8 | No card for article contractions (do/da/no/na) despite being in notes | Medium |

**Overall card count:** 12 (across bundled items, true atomic count ~8)  
**Estimated usable cards:** 6/12 (~50%)
