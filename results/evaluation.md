# Evaluation — Prompt Version Comparison

This document summarizes the evaluation framework used to compare prompt versions and tracks quality across iterations.

---

## Evaluation Rubric

Each flashcard is scored on five dimensions (0–2 per dimension, max 10):

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| **Atomicity** | Multiple concepts in one card | Mostly one concept, minor bundling | Exactly one concept per card |
| **Accuracy** | Factually wrong or fabricated | Correct but missing nuance | Fully accurate, preserves nuance |
| **Clarity** | Ambiguous or confusing | Understandable but wordy | Clear, natural, learner-friendly |
| **Recall Value** | Hard to use for self-testing | Functional but not optimal | Strong cue → answer structure |
| **Noise Filtering** | Includes meta-text or irrelevant info | Mostly clean | No noise from source material |

---

## Aggregate Scores by Version

Scored on a random sample of 10 cards per version by a human reviewer.

| Version | Atomicity | Accuracy | Clarity | Recall Value | Noise Filtering | **Avg Score /10** |
|---|---|---|---|---|---|---|
| v1 | 0.8 | 1.7 | 1.4 | 1.2 | 1.3 | **6.4** |
| v2 | 1.8 | 1.9 | 1.7 | 1.6 | 2.0 | **9.0** |
| v3 | 1.9 | 2.0 | 1.9 | 1.8 | 2.0 | **9.6** |

---

## Usability Rate (Cards Suitable for Direct Use)

| Version | Cards Generated | Usable | Usability Rate |
|---|---|---|---|
| v1 | ~12 (surface) | 6 | 50% |
| v2 | 31 | 28 | 90% |
| v3 | 36 | 35 | 97% |

---

## Key Failure Patterns by Version

### v1 Failures

**Bundling** — Most common failure. The model consistently merged multiple vocabulary items or grammar rules into single cards when the prompt did not explicitly prohibit it.

> Example: All seven verb conjugations were output as one card instead of seven atomic cards.

**Noise inclusion** — Without explicit instruction to ignore meta-comments, the model sometimes incorporated the source text's informal tone or personal notes into card text.

**Incompleteness** — Only a subset of the notes were extracted; the model appeared to stop or skip sections without indication.

---

### v2 Failures

**Soft bundling** — Greetings (bom dia / boa tarde / boa noite) were grouped in one card. Technically violates atomicity but low severity for recall.

**Missing distinctions** — The dois/duas gender distinction was not surfaced as a standalone card despite being in the notes and being a common learner error.

**Flat output** — All cards look identical. No signals for learner progression or review prioritization.

---

### v3 Failures

**Reasoning overhead** — The chain-of-thought preamble adds ~150 tokens. For short inputs this is acceptable; at production scale (hundreds of note segments per day) this cost should be evaluated against quality gains from the reasoning step.

**Unvalidated DIFFICULTY labels** — Labels are self-reported by the model. Without ground-truth learner data, intermediate vs. advanced distinctions may be inconsistent across runs.

---

## Regression Test Cases

The following inputs are used as a regression suite to catch regressions across future prompt versions.

| Test ID | Input Snippet | Expected Behavior | v1 | v2 | v3 |
|---|---|---|---|---|---|
| RT-01 | "ser vs estar THIS IS CONFUSING" | Meta-comment excluded from output | ❌ | ✅ | ✅ |
| RT-02 | "cem (but cento when there's more after it)" | Two separate cards for cem vs cento | ❌ | ✅ | ✅ |
| RT-03 | "dois/duas (feminine dois!!)" | Dedicated card for gender agreement | ❌ | ❌ | ✅ |
| RT-04 | "lh = like the lli in million" | Card anchored to example word (filho) | ❌ | ⚠️ | ✅ |
| RT-05 | Ser/estar exception (location) | Exception gets its own card, not bundled | ❌ | ✅ | ✅ |
| RT-06 | 7 verb conjugations | 7 separate cards, one per verb | ❌ | ✅ | ✅ |
| RT-07 | "ugh I keep forgetting numbers" | No noise in number cards | ⚠️ | ✅ | ✅ |

Legend: ✅ Pass | ❌ Fail | ⚠️ Partial

---

## Observations & Next Steps

**What worked:**
- Explicit formatting rules in v2 eliminated ~95% of noise and bundling
- Few-shot examples in v3 meaningfully improved pronunciation card structure and surfaced the dois/duas distinction
- Chain-of-thought reasoning helped the model make better splitting decisions on ambiguous content

**Open experiments to run:**
1. Test v3 on longer, more complex input (e.g. verb tense tables) to check for reasoning quality degradation
2. A/B test DIFFICULTY-sorted card decks with real learners to validate model-assigned labels
3. Try a v4 with a system prompt (model-level) separation of rules vs. per-call user prompt — may reduce per-call token cost
4. Evaluate whether adding a negative example to the few-shot (showing a *bad* pronunciation card) further reduces abstract, anchor-free cards

**Prompt versioning principle:** Every prompt change is tracked in `/prompts/` with rationale and pre-test hypotheses, so improvements can be attributed to specific changes rather than general iteration.
