import json
from pathlib import Path

REQUIRED_FIELDS = ["id", "title", "why", "lesson", "question", "answer", "retry_hint"]


def check_topics(topics_dir: Path) -> bool:
    files = sorted(topics_dir.glob("*.json"))
    if not files:
        print("No .json files found in topics/.")
        return False

    all_ok = True
    seen_ids: set[str] = set()

    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"[ERROR] {path.name}: Invalid JSON ({exc})")
            all_ok = False
            continue

        if not isinstance(data, dict):
            print(f"[ERROR] {path.name}: Top-level item must be a JSON object.")
            all_ok = False
            continue

        missing = [field for field in REQUIRED_FIELDS if not str(data.get(field, "")).strip()]
        if missing:
            print(f"[ERROR] {path.name}: Missing or empty fields -> {', '.join(missing)}")
            all_ok = False
            continue

        topic_id = str(data["id"])
        if topic_id in seen_ids:
            print(f"[ERROR] {path.name}: Duplicate id '{topic_id}'")
            all_ok = False
        seen_ids.add(topic_id)

        print(f"[OK] {path.name} -> {data['title']}")

    return all_ok


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    ok = check_topics(base_dir / "topics")
    if not ok:
        raise SystemExit(1)