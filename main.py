"""Write one funny one-liner to /output/entry.txt."""

import os

LINE = "I told my suitcase there would be no vacation this year, and now I am dealing with emotional baggage."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip())

if __name__ == "__main__":
    main()
