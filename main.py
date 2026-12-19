import os

LINE = "Day three: my subagent returned a summary of the five-minute task I delegated to it, then asked for five more minutes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
