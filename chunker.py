from pathlib import Path
import re

INPUT_DIR = Path("extracted/why_nations_fail")
OUTPUT_DIR = Path("chunks/why_nations_fail")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MAX_WORDS = 1800

def split_into_chunks(text, max_words=1800):
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = []
    current_words = 0

    for para in paragraphs:
        words = para.split()
        if current_words + len(words) > max_words and current:
            chunks.append("\n\n".join(current))
            current = [para]
            current_words = len(words)
        else:
            current.append(para)
            current_words += len(words)

    if current:
        chunks.append("\n\n".join(current))

    return chunks

chunk_counter = 1

for chapter_file in sorted(INPUT_DIR.glob("*.txt")):
    text = chapter_file.read_text(encoding="utf-8")
    chunks = split_into_chunks(text, MAX_WORDS)

    for chunk in chunks:
        out_file = OUTPUT_DIR / f"{chunk_counter:04d}.txt"
        out_file.write_text(chunk, encoding="utf-8")
        chunk_counter += 1

print(f"Created {chunk_counter - 1} chunks.")