#!/usr/bin/env python3
import os

WORD = "Buffering..."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print("Wi-Fi word written")
if __name__ == "__main__": main()
