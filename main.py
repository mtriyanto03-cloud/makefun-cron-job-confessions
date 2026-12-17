import os

LINE = (
    "At 03:17 my cron fired faithfully, but I pointed it at last month's "
    "folder; it cleaned nothing, so I fixed the path and added an alert."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
