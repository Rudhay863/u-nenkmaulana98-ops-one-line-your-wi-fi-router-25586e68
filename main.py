import os

LINE = "I don't crash at the plot twist; I resign, because you taped 'pleasework123' to my forehead and still call me 'the blinky thing'."

def main() -> None:
    # One deadpan sentence, well under the 280-character gate.
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
