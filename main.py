import os

LINE = "Break-Glass — Santa's backup reindeer, waiting behind a little red pane marked 'in case of fog'."


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
