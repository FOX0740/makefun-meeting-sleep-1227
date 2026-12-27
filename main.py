"""Write the meeting-nap excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry — I wasn't asleep, I was stress-testing our disaster-recovery "
    "plan by simulating a meeting with no agenda, no decisions, and no "
    "survivors."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert "\n" not in ENTRY and len(ENTRY) <= 160


if __name__ == "__main__":
    main()
