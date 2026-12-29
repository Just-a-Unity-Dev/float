import json
from pathlib import Path


DEFAULT_TABLE = Path(__file__).resolve().parents[1] / "modifiers.json"


def load_modifiers(path: Path = DEFAULT_TABLE) -> dict[int, int]:
    """Read a non-empty JSON object mapping integer scores to integer modifiers."""
    with path.open(encoding="utf-8") as source:
        table = json.load(source)
    if not isinstance(table, dict) or not table:
        raise ValueError("expected a non-empty object of scores and modifiers")

    modifiers = {}
    for key, value in table.items():
        score = int(key)
        if str(score) != key or not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"invalid modifier entry for score {key!r}")
        modifiers[score] = value
    return modifiers
