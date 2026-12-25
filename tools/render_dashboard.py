#!/usr/bin/env python3
"""Render a portable Lovelace dashboard locally; no network or credentials."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = re.compile(r"\b(?:vacuum|sensor|binary_sensor|select|number)\.narwal_example_[a-z0-9_]+\b")
ENTITY_ID = re.compile(r"[a-z0-9_]+\.[a-z0-9_]+")


def required_entities(template):
    return sorted(set(PLACEHOLDER.findall(json.dumps(template, ensure_ascii=False))))


def render(template, mapping):
    if not isinstance(mapping, dict):
        raise ValueError("Mapping must be a JSON object.")
    required = required_entities(template)
    missing = [key for key in required if not mapping.get(key)]
    if missing:
        raise ValueError("Missing entity IDs:\n  " + "\n  ".join(missing))
    used = {}
    for key in required:
        value = mapping[key]
        if not isinstance(value, str) or not ENTITY_ID.fullmatch(value):
            raise ValueError(f"{key}: expected a valid Home Assistant entity ID")
        if value.split(".")[0] != key.split(".")[0]:
            raise ValueError(f"{key}: expected entity domain {key.split('.')[0]}")
        if PLACEHOLDER.fullmatch(value):
            raise ValueError(f"{key}: replace the example entity ID with a real one")
        if value in used:
            raise ValueError(f"{key} and {used[value]} use the same entity ID; check the mapping")
        used[value] = key

    def replace(node):
        if isinstance(node, dict):
            return {key: replace(value) for key, value in node.items()}
        if isinstance(node, list):
            return [replace(value) for value in node]
        if isinstance(node, str):
            return PLACEHOLDER.sub(lambda match: mapping[match.group()], node)
        return node

    return replace(template)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--variant", choices=("full", "live-only"), default="full")
    parser.add_argument("--entities", type=Path, default=Path("entities.local.json"))
    parser.add_argument("--output", type=Path, default=Path("dashboard.generated.json"))
    parser.add_argument("--list-entities", action="store_true", help="List required placeholders")
    parser.add_argument("--force", action="store_true", help="Allow replacing an existing output file")
    args = parser.parse_args()
    try:
        template = json.loads((ROOT / "dashboard" / f"{args.variant}.template.json").read_text(encoding="utf-8"))
        if args.list_entities:
            print("\n".join(required_entities(template)))
            return
        mapping = json.loads(args.entities.read_text(encoding="utf-8"))
        result = render(template, mapping)
        mode = "w" if args.force else "x"
        with args.output.open(mode, encoding="utf-8") as output:
            json.dump(result, output, ensure_ascii=False, indent=2)
            output.write("\n")
        print(f"Wrote {args.output}. Review all entity mappings before importing into Home Assistant.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
