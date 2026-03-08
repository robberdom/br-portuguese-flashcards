"""
run_eval.py — Run prompt versions against sample notes and save outputs

Usage:
    python3 scripts/run_eval.py --prompt v1 --input dataset/sample_notes.txt
    python3 scripts/run_eval.py --prompt v2 --input dataset/sample_notes.txt
    python3 scripts/run_eval.py --all

Requires:
    python3 -m pip install groq
    GROQ_API_KEY environment variable set
    Get a free key at: https://console.groq.com
"""

import os
import argparse
from pathlib import Path
from datetime import datetime
import json

try:
    from groq import Groq
except ImportError:
    print("Install the Groq SDK: python3 -m pip install groq")
    exit(1)

# Resolve paths relative to the project root (one level up from /scripts/)
ROOT = Path(__file__).parent.parent

PROMPT_VERSIONS = {
    "v1": ROOT / "prompts/v1_basic_prompt.md",
    "v2": ROOT / "prompts/v2_structured_prompt.md",
    "v3": ROOT / "prompts/v3_reasoning_prompt.md",
}

MODEL = "llama-3.3-70b-versatile"  # Free on Groq — fast and capable


def load_file(path) -> str:
    return Path(path).read_text(encoding="utf-8")


def extract_prompt_template(prompt_md: str) -> str:
    """Pull the prompt text from inside the ```...``` block in the markdown file."""
    lines = prompt_md.split("\n")
    inside = False
    prompt_lines = []
    for line in lines:
        if line.strip() == "```" and not inside:
            inside = True
            continue
        if line.strip() == "```" and inside:
            break
        if inside:
            prompt_lines.append(line)
    return "\n".join(prompt_lines)


def run_prompt(version: str, notes: str) -> dict:
    prompt_md = load_file(PROMPT_VERSIONS[version])
    template = extract_prompt_template(prompt_md)
    filled = template.replace("{{notes}}", notes)

    print(f"\n[{version}] Sending to {MODEL}...")
    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": filled}],
        temperature=0.2,
    )

    output = response.choices[0].message.content
    tokens_used = response.usage.total_tokens

    return {
        "version": version,
        "model": MODEL,
        "timestamp": datetime.now().isoformat(),
        "tokens_used": tokens_used,
        "output": output,
    }


def count_cards(output: str) -> int:
    """Rough count of flashcards based on Q: prefix."""
    return output.count("\nQ:") + (1 if output.startswith("Q:") else 0)


def save_result(result: dict, version: str):
    out_dir = ROOT / "results"
    out_dir.mkdir(exist_ok=True)

    md_path = out_dir / f"{version}_live_output.md"
    card_count = count_cards(result["output"])
    md_content = f"""# {version} Live Output

**Model:** {result["model"]}  
**Timestamp:** {result["timestamp"]}  
**Tokens used:** {result["tokens_used"]}  
**Cards generated:** ~{card_count}

---

{result["output"]}
"""
    md_path.write_text(md_content, encoding="utf-8")

    json_path = out_dir / f"{version}_metadata.json"
    meta = {k: v for k, v in result.items() if k != "output"}
    meta["card_count_approx"] = card_count
    json_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    print(f"[{version}] Saved → {md_path} ({card_count} cards, {result['tokens_used']} tokens)")


def main():
    parser = argparse.ArgumentParser(description="Run flashcard prompt evaluations")
    parser.add_argument("--prompt", choices=["v1", "v2", "v3"], help="Which prompt version to run")
    parser.add_argument("--input", default=str(ROOT / "dataset/sample_notes.txt"), help="Path to notes file")
    parser.add_argument("--all", action="store_true", help="Run all prompt versions")
    args = parser.parse_args()

    if not os.environ.get("GROQ_API_KEY"):
        print("Error: GROQ_API_KEY not set")
        print("Get a free key at: https://console.groq.com")
        exit(1)

    notes = load_file(args.input)
    versions_to_run = ["v1", "v2", "v3"] if args.all else [args.prompt]

    for version in versions_to_run:
        result = run_prompt(version, notes)
        save_result(result, version)

    print("\nDone. Check /results for outputs.")


if __name__ == "__main__":
    main()
