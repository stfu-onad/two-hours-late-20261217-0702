import os

TEXT = "Boss, sorry: my alarm filed for divorce, the snooze button won custody, and I woke up two hours into my own apology. Coming now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
