# v2 Output — Structured Prompt Results

**Prompt version:** v2_structured_prompt.md  
**Input:** dataset/sample_notes.txt  
**Model:** gpt-4o  
**Date:** 2025-03-06

---

## Raw Output

Q: What does "oi" mean in Brazilian Portuguese?
A: Hi (casual greeting)

Q: What does "olá" mean?
A: Hello (slightly more formal greeting)

Q: What does "tudo bem?" mean and what's a typical response?
A: "Everything good?" — a common greeting. Typical responses: tudo bom or tudo ótimo.

Q: What are the three time-of-day greetings in Portuguese?
A: Bom dia (good morning), boa tarde (good afternoon), boa noite (good evening/night)

Q: When do you use "ser" in Portuguese?
A: For permanent or defining characteristics — nationality, identity. E.g. Eu sou brasileiro (I am Brazilian).

Q: When do you use "estar" in Portuguese?
A: For temporary states. E.g. Estou cansado (I am tired), Estou em casa (I am at home).

Q: "Estar" is for temporary states — what is the exception?
A: Location uses "estar" even when permanent. E.g. O banco está na rua principal (The bank is on the main street).

Q: How do you say 100 in Portuguese, and when does it change form?
A: Cem for exactly 100. Becomes cento when followed by more digits — e.g. cento e vinte (120).

Q: What is the eu form of "ir" (to go)?
A: Eu vou (irregular)

Q: What is the eu form of "ter" (to have)?
A: Eu tenho (irregular)

Q: What is the eu form of "fazer" (to do/make)?
A: Eu faço (irregular)

Q: What is the eu form of "falar" (to speak)?
A: Eu falo

Q: What is the eu form of "comer" (to eat)?
A: Eu como

Q: What is the eu form of "poder" (can/to be able to)?
A: Eu posso

Q: What is the eu form of "querer" (to want)?
A: Eu quero

Q: What does "feijão" mean and why is it culturally significant?
A: Beans. Arroz com feijão (rice and beans) is a staple dish in Brazil.

Q: What does "sobremesa" mean?
A: Dessert

Q: What does "suco" mean?
A: Juice

Q: How is the nasal vowel "ão" pronounced? (e.g. não)
A: No English equivalent — closest is "nowng" with nasal resonance.

Q: How is "lh" pronounced in Brazilian Portuguese? (e.g. filho)
A: Like the "lli" in "million" — FEE-lyo

Q: How is "nh" pronounced? (e.g. vinho)
A: Like the Spanish "ñ" — VEE-nyo

Q: How is "r" pronounced at the start of a word in Brazilian Portuguese? (e.g. Rio)
A: As a guttural "h" sound — Rio sounds like HEE-oh

Q: How is "x" pronounced in Brazilian Portuguese? (e.g. caixa)
A: As "sh" — caixa (box) sounds like KAI-sha

Q: How do you say "I don't understand" in Portuguese?
A: Não entendo

Q: How do you ask "Can you repeat?" in Portuguese?
A: Pode repetir?

Q: How do you ask someone to speak more slowly in Portuguese?
A: Fala mais devagar, por favor

Q: How do you ask where the bathroom is?
A: Onde fica o banheiro?

Q: How do you ask "How much does it cost?"
A: Quanto custa?

Q: What are the two ways to say "my name is ___" in Portuguese?
A: Me chamo ___ or Meu nome é ___

Q: What are the definite articles in Portuguese?
A: Masculine: o (sing.), os (pl.) / Feminine: a (sing.), as (pl.)

Q: What contraction forms when "em" combines with "o" or "a"?
A: em + o = no / em + a = na

Q: What contraction forms when "de" combines with "o" or "a"?
A: de + o = do / de + a = da

---

## Issues Observed

| # | Issue | Severity |
|---|---|---|
| 1 | "Tudo bem?" card still bundles question + response — could be two cards | Low |
| 2 | "Three greetings" card bundles three items in one card | Medium |
| 3 | No card for "dois/duas" gender distinction — notable and in notes | Medium |
| 4 | Pronunciation cards are accurate but still abstract — no example of practicing in context | Low |
| 5 | No difficulty or category tagging — all cards look identical to a learner | Low |

**Overall card count:** 31  
**Estimated usable cards:** 28/31 (~90%)  
**Key improvement over v1:** Cards are now atomic, noise-free, and consistently formatted. Exception cases (ser/estar, cem/cento) are correctly separated.
