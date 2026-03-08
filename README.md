# flashcard-prompt-evals

A prompt engineering project exploring how to reliably transform raw, messy study notes into high-quality flashcards using LLMs — with a focus on Brazilian Portuguese language learning.

Built as a systematic eval framework: each prompt version is documented with hypotheses, tested against the same input dataset, and evaluated against a consistent rubric.

---

## Why This Exists

Turning raw notes into flashcards sounds simple. It isn't.

A naive prompt produces bundled cards, hallucinates structure, includes the user's meta-comments ("ugh I keep forgetting this"), and buries important distinctions like *cem vs. cento* or the *ser/estar location exception* inside single overloaded cards.

This project tracks the progression from a one-line prompt to a reasoning-augmented few-shot prompt — documenting what broke, what fixed it, and what's still open.

---

## Project Structure

```
flashcard-prompt-evals/
│
├── prompts/
│   ├── v1_basic_prompt.md         # Baseline: minimal instruction
│   ├── v2_structured_prompt.md    # Adds format rules + noise filtering
│   └── v3_reasoning_prompt.md     # Adds chain-of-thought + few-shot examples
│
├── dataset/
│   └── sample_notes.txt           # Raw, messy Brazilian Portuguese study notes
│
├── results/
│   ├── v1_outputs.md              # Model output + issue analysis
│   ├── v2_outputs.md
│   ├── v3_outputs.md
│   └── evaluation.md              # Rubric, scores, regression tests, next steps
│
├── scripts/
│   └── run_eval.py                # Run any prompt version against the dataset via Groq API
│
└── README.md
```

---

## Prompt Evolution

### v1 — Basic Prompt
```
Convert the following study notes into flashcards.

Notes:
{{notes}}
```

**Result:** ~50% usable cards. Bundled content, inconsistent format, meta-text leaked into output.

---

### v2 — Structured Prompt

Adds explicit Q:/A: format, one-concept-per-card rule, and noise filtering instructions.

**Result:** ~90% usable cards. Bundling eliminated. Format consistent. Missing: edge case handling, card prioritization.

---

### v3 — Reasoning + Few-Shot Prompt

Adds:
- Chain-of-thought reasoning step before output
- Few-shot examples showing good vs. bad cards (including a pronunciation example)
- `DIFFICULTY` and `TAG` metadata fields per card

**Result:** ~97% usable cards. Surfaced the *dois/duas* gender distinction (missed in v2). Pronunciation cards anchored to concrete example words. Remaining issues: unvalidated difficulty labels, reasoning token overhead at scale.

---

## Evaluation Rubric

Each card is scored across five dimensions (0–2 each):

| Dimension | What It Measures |
|---|---|
| Atomicity | One concept per card |
| Accuracy | Factually correct, nuance preserved |
| Clarity | Natural, learner-friendly phrasing |
| Recall Value | Strong cue → answer structure |
| Noise Filtering | No meta-text from source |

**Aggregate scores:**

| Version | Score /10 | Usable Cards |
|---|---|---|
| v1 | 6.4 | ~50% |
| v2 | 9.0 | ~90% |
| v3 | 9.6 | ~97% |

Full rubric and regression test suite in [`results/evaluation.md`](results/evaluation.md).

---

## Regression Tests

A set of 7 test cases is used to prevent regressions across prompt versions:

| Test | Description | v1 | v2 | v3 |
|---|---|---|---|---|
| RT-01 | Exclude meta-comments ("THIS IS CONFUSING") | ❌ | ✅ | ✅ |
| RT-02 | Split cem vs. cento into separate cards | ❌ | ✅ | ✅ |
| RT-03 | Dedicated card for dois/duas gender distinction | ❌ | ❌ | ✅ |
| RT-04 | Pronunciation cards anchored to example word | ❌ | ⚠️ | ✅ |
| RT-05 | Ser/estar location exception on its own card | ❌ | ✅ | ✅ |
| RT-06 | 7 verb conjugations → 7 separate cards | ❌ | ✅ | ✅ |
| RT-07 | No noise in number cards | ⚠️ | ✅ | ✅ |

---

## Running the Eval Script

```bash
# Install dependency
pip install groq

# Set your API key
export GROQ_API_KEY=your_key_here

# Run a single version
python scripts/run_eval.py --prompt v3 --input dataset/sample_notes.txt

# Run all versions and compare
python scripts/run_eval.py --all
```

Outputs are saved to `/results/` as markdown and JSON.

---

## Open Questions

- Does the v3 reasoning step justify its ~150-token overhead at production scale?
- Can `DIFFICULTY` labels be validated against real learner data?
- Would a `v4` with a system prompt (separating rules from per-call content) reduce cost without quality loss?
- How does prompt quality degrade on longer, more complex inputs (e.g. full grammar tables)?

---

## Dataset

`dataset/sample_notes.txt` simulates realistic user study notes: informal tone, typos, mixed structure, personal comments, incomplete sentences. This is intentional — the goal is prompts that are robust to real-world input, not clean structured text.

The content covers beginner/intermediate Brazilian Portuguese: greetings, ser vs. estar, numbers, present tense conjugations, food vocabulary, pronunciation patterns, useful phrases, and definite articles.

---

## Stack

- **Model:** free tier via Groq API
- **Language:** Python (eval runner), Markdown (prompts + results)
- **Eval approach:** Manual scoring against rubric + automated regression test cases
