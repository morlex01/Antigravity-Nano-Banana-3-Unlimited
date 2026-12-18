#!/usr/bin/env python3
"""Local visual-prompt studio. No network calls or provider API usage."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRESETS_PATH = ROOT / "presets" / "visual-presets.json"
HISTORY_PATH = ROOT / ".studio-history.jsonl"
VALID_RATIOS = ("1:1", "4:3", "3:4", "16:9", "9:16", "5:2", "2:3", "3:2")


def load_presets(path=PRESETS_PATH):
    with Path(path).open(encoding="utf-8") as handle:
        presets = json.load(handle)
    if not isinstance(presets, dict):
        raise ValueError("Preset file must be a JSON object")
    return presets


def build_prompt(subject, preset, style="", aspect_ratio="16:9", avoid=""):
    """Create a self-contained visual brief with explicit guardrails."""
    if not subject or not subject.strip():
        raise ValueError("Subject must not be empty")
    if aspect_ratio not in VALID_RATIOS:
        raise ValueError("Unsupported aspect ratio")
    sections = [
        "VISUAL GENERATION BRIEF",
        f"Subject: {subject.strip()}",
        f"Goal: {preset['goal']}",
        f"Composition: {preset['composition']}",
        f"Lighting: {preset['lighting']}",
        f"Materials and detail: {preset['details']}",
        f"Format: {aspect_ratio} aspect ratio",
    ]
    if style.strip():
        sections.append(f"Additional style: {style.strip()}")
    if avoid.strip():
        sections.append(f"Avoid: {avoid.strip()}")
    sections.append("Maintain consistency with the subject. Do not invent logos or brand names.")
    return "\n".join(sections) + "\n"


def append_history(record, path=HISTORY_PATH):
    with Path(path).open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def read_history(path=HISTORY_PATH):
    target = Path(path)
    if not target.exists():
        return []
    records = []
    with target.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                records.append(json.loads(line))
    return records


def build_parser():
    parser = argparse.ArgumentParser(description="Local Antigravity × Banana visual brief builder")
    parser.add_argument("--list-presets", action="store_true", help="List available visual presets")
    parser.add_argument("--history", action="store_true", help="Show local prompt history")
    parser.add_argument("--preset", help="Preset name from presets/visual-presets.json")
    parser.add_argument("--subject", help="Subject of the image")
    parser.add_argument("--style", default="", help="Additional style notes")
    parser.add_argument("--aspect-ratio", choices=VALID_RATIOS, default="16:9")
    parser.add_argument("--avoid", default="", help="Unwanted artifacts or subjects")
    parser.add_argument("--estimated-cost", type=float, default=0.0, help="User-provided USD estimate")
    parser.add_argument("--output", help="Optional path for generated prompt")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    presets = load_presets()

    if args.list_presets:
        for name, preset in presets.items():
            print(f"{name}: {preset['goal']}")
        return 0

    if args.history:
        records = read_history()
        if not records:
            print("No local history yet.")
        else:
            for record in records:
                print(f"{record['timestamp']} | {record['preset']} | ${record['estimated_cost_usd']:.2f} | {record['subject']}")
            print(f"Total estimated spend: ${sum(r['estimated_cost_usd'] for r in records):.2f}")
        return 0

    if not args.preset or not args.subject:
        parser.error("--preset and --subject are required unless using --list-presets or --history")
    if args.preset not in presets:
        parser.error(f"Unknown preset: {args.preset}. Choose from: {', '.join(presets)}")
    if not 0 <= args.estimated_cost < 1_000_000:
        parser.error("--estimated-cost must be a non-negative amount below 1,000,000")

    prompt = build_prompt(args.subject, presets[args.preset], args.style, args.aspect_ratio, args.avoid)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(prompt, encoding="utf-8")
        print(f"Wrote visual brief to {output}")
    else:
        print(prompt)

    append_history({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "preset": args.preset,
        "subject": args.subject,
        "aspect_ratio": args.aspect_ratio,
        "estimated_cost_usd": args.estimated_cost,
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
