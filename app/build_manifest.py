import json
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    topics_dir = root / "topics"

    manifest = {
        "general": [],
        "mechatronics": [],
        "ee": [],
    }

    for json_path in sorted(topics_dir.rglob("*.json")):
        if json_path.name == "manifest.json":
            continue

        rel_from_topics = json_path.relative_to(topics_dir).as_posix()
        web_path = f"../topics/{rel_from_topics}"

        if (
            rel_from_topics.startswith("general/")
            or rel_from_topics.startswith("general_math_logic/")
            or "Foundations" in rel_from_topics
            or "Logic" in rel_from_topics
            or "Ratios" in rel_from_topics
            or "Smart Hacks" in rel_from_topics
        ):
            manifest["general"].append(web_path)
        elif rel_from_topics.startswith("mechatronics_robotics/"):
            manifest["mechatronics"].append(web_path)
        elif rel_from_topics.startswith("electrical_electronics/"):
            manifest["ee"].append(web_path)

    out_file = topics_dir / "manifest.json"
    out_file.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(
        f"Wrote {out_file}: "
        f"general={len(manifest['general'])}, "
        f"mechatronics={len(manifest['mechatronics'])}, "
        f"ee={len(manifest['ee'])}"
    )


if __name__ == "__main__":
    main()