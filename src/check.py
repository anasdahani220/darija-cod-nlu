"""Check a labelled .jsonl file. Usage: python src/check.py data/real/messages.jsonl"""
import json
import re
import sys

# 1. The only labels we accept (same as docs/labels.md)
INTENTS = {"order", "availability", "price", "delivery",
           "track_order", "confirm", "cancel_or_return", "other"}
DETAILS = {"PRODUCT", "QTY", "COLOR", "SIZE", "CITY"}
TAGS = {"O"} | {f"{p}-{d}" for p in "BI" for d in DETAILS}

# 2. A Moroccan phone number: 06..., 07..., 05... or +212...
PHONE = re.compile(r"(?:\+212|00212|0)[\s.-]?[5-7](?:[\s.-]?\d){8}")


# 3. Find the mistakes in one message
def find_errors(row):
    tokens, tags = row.get("tokens", []), row.get("tags", [])
    errors = []
    if not tokens:
        errors.append("no tokens")
    if len(tokens) != len(tags):
        errors.append(f"{len(tokens)} words but {len(tags)} tags")
    if row.get("intent") not in INTENTS:
        errors.append(f"unknown intent: {row.get('intent')}")
    if row.get("source") not in {"real", "synthetic"}:
        errors.append("source must be real or synthetic")
    previous = "O"
    for tag in tags:
        if tag not in TAGS:
            errors.append(f"unknown tag: {tag}")
        elif tag.startswith("I-") and previous[2:] != tag[2:]:
            errors.append(f"{tag} must come after B-{tag[2:]}")
        previous = tag
    if PHONE.search(" ".join(tokens)):
        errors.append("phone number found: replace it with [PHONE]")
    return errors


# 4. Read the file line by line and print the result
def main(path):
    good = bad = 0
    with open(path, encoding="utf-8-sig") as file:
        for number, line in enumerate(file, start=1):
            if not line.strip():
                continue
            try:
                errors = find_errors(json.loads(line))
            except json.JSONDecodeError as error:
                errors = [f"invalid JSON: {error.msg}"]
            if errors:
                bad += 1
                print(f"Line {number}: " + "; ".join(errors))
            else:
                good += 1
    print(f"{good} correct, {bad} with errors")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
