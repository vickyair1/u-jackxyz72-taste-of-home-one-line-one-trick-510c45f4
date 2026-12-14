from pathlib import Path

LINE = (
    "Mum's pork gyoza taste like home: she floods the sizzling pan with a "
    "teaspoon of flour in half a cup of water, slams the lid, and the "
    "bottoms set into shattering golden lace we fight over like heirs."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
