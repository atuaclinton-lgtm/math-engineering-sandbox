import json
import random
from pathlib import Path


def run_lesson(topic_path: Path, tried_ids: set[str]) -> None:
    data = json.loads(topic_path.read_text(encoding="utf-8"))
    tried_ids.add(data["id"])

    print(f"\n=== {data['title']} ===")
    print(f"Why it matters: {data['why']}")
    print(f"How it works: {data['lesson']}\n")
    print("Tip: Type 'hint' for a quick clue or 'deep' for a deeper breakdown.\n")

    while True:
        user_input = input(f"Try this: {data['question']} -> ").strip()
        cmd = user_input.lower()

        if cmd == "hint":
            print(f"Hint: {data['retry_hint']}\n")
            continue

        if cmd == "deep":
            deep_text = data.get("deep_explanation") or (
                f"Think of it in two small pieces: first check {data['retry_hint'].lower()} "
                f"Then tie it back to: {data['lesson']}"
            )
            print(f"\n--- Deeper Breakdown ---\n{deep_text}\n")
            continue

        if cmd == data["answer"].lower():
            print("Nice! You got it.")
            return

        print("Not quite. Try again, type 'hint', or type 'deep' for a fuller breakdown.")


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    topics_dir = base_dir / "topics"
    topic_files = sorted(topics_dir.glob("*.json"))
    tried_ids: set[str] = set()

    if not topic_files:
        print("No topic files found in topics/.")
        return

    while True:
        print("\n--- Pick a Math Topic ---")
        lessons = [json.loads(p.read_text(encoding="utf-8")) for p in topic_files]
        for idx, lesson in enumerate(lessons, start=1):
            status = " [done]" if lesson["id"] in tried_ids else ""
            print(f"{idx}. {lesson['title']}{status}")
        print("r. Random topic (free roam)")
        print("q. Quit")

        choice = input("Choose a number, 'r', or 'q': ").strip().lower()
        if choice == "q":
            print(f"You tried {len(tried_ids)} of {len(lessons)} topics. See you next time!")
            break

        if choice == "r":
            run_lesson(random.choice(topic_files), tried_ids)
            continue

        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(topic_files):
                run_lesson(topic_files[num - 1], tried_ids)
                continue

        print("Pick a valid number from the list, 'r', or 'q'.")


if __name__ == "__main__":
    main()