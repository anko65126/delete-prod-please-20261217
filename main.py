"""Write the polite production-deletion note to /output/entry.txt."""

import os

MESSAGE = (
    "Please accept my apologies: I have deleted the production database, "
    "all 2.4 million rows, and the backup was a screenshot of the word "
    "'backup'; I have politely scheduled the restore for never."
)


def emit():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(MESSAGE + "\n")


if __name__ == "__main__":
    emit()
