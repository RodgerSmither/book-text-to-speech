from pathlib import Path

CHUNKS_DIR = Path("chunks/why_nations_fail")  # change if needed

total_words = 0
file_count = 0

for file_path in sorted(CHUNKS_DIR.rglob("*.txt")):
    text = file_path.read_text(encoding="utf-8", errors="ignore")
    word_count = len(text.split())
    total_words += word_count
    file_count += 1
    print(f"{file_path}: {word_count} words")

print("\n--- Summary ---")
print(f"Text files counted: {file_count}")
print(f"Total words: {total_words}")