"""Santa's late delivery excuse, written to the entry file."""
from pathlib import Path

TEXT = "Sorry I'm late. The reindeer unionized, the sleigh forced a software update, and someone left out oat milk. Oat milk, Kevin. Kevin."


def emit() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
