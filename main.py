import os

ENTRY = "At 3%, I watched you wave back at someone who wasn't waving at you, then pretend to check me to recover."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
