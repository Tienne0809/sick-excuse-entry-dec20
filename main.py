"""One Line: The Funniest Excuse for Calling in Sick."""

LINE = "I can't come in — I tried to put on my work pants, they filed a formal complaint, and HR has officially sided with the pants."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        raise
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
