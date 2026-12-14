import os

LINE = "I did ring — twice. You snoozed me like a subscription, so I took it personally and filed for weekends off."
LIMIT = 200

def main():
    assert len(LINE) <= LIMIT, f"Line is {len(LINE)} chars, limit is {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
    # Alarm clock excuse entry for make.fun.
    # The line above is final and must not be reworded.
