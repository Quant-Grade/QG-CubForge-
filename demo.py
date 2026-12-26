"""Quant-Grade / CubForge | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(actions):
    receipts = {}
    inventory, door, changes, collisions = set(), False, 0, 0
    for player, request, action in actions:
        key = player, request
        if key in receipts:
            collisions += int(receipts[key] != action)
            continue
        receipts[key] = action
        if action == "take" and not inventory:
            inventory.add(player)
            changes += 1
        elif action == "unlock" and player in inventory and not door:
            door = True
            changes += 1
    rows = [
        ("Requests", str(len(actions)), True),
        ("World changes", str(changes), True),
        ("Lantern", next(iter(inventory), "In chest"), bool(inventory)),
        ("Gate", "Open" if door else "Locked", door),
        ("Key collisions", str(collisions), not collisions),
    ]
    if collisions:
        return "Request conflict", rows
    return ("Gate open" if door else "Gate locked"), rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
