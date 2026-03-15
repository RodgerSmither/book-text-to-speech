from pathlib import Path
import re
import unicodedata

INPUT_DIR = Path("chunks")
OUTPUT_DIR = Path("normalized_chunks")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("‘", "'").replace("’", "'")
    text = text.replace("—", " - ")
    text = text.replace("–", "-")
    text = text.replace("\xa0", " ")
    text = text.replace("\t", " ")

    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"([,.;:!?])([^\s\"'])", r"\1 \2", text)
    text = re.sub(r"[ ]{2,}", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"(?m)^\s*\d+\s*$\n?", "", text)

    lines = text.split("\n")
    rebuilt = []
    buffer = ""

    for line in lines:
        stripped = line.strip()

        if not stripped:
            if buffer:
                rebuilt.append(buffer.strip())
                buffer = ""
            rebuilt.append("")
            continue

        if buffer:
            if not re.search(r'[.!?:"\']$', buffer):
                buffer += " " + stripped
            else:
                rebuilt.append(buffer.strip())
                buffer = stripped
        else:
            buffer = stripped

    if buffer:
        rebuilt.append(buffer.strip())

    text = "\n".join(rebuilt)
    text = re.sub(r"[ ]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip() + "\n"

txt_files = sorted(INPUT_DIR.rglob("*.txt"))
count = 0

for file_path in txt_files:
    rel_path = file_path.relative_to(INPUT_DIR)
    out_path = OUTPUT_DIR / rel_path
    out_path.parent.mkdir(parents=True, exist_ok=True)

    raw_text = file_path.read_text(encoding="utf-8", errors="ignore")
    clean_text = normalize_text(raw_text)
    out_path.write_text(clean_text, encoding="utf-8")

    count += 1
    print(f"Normalized: {rel_path}")

print(f"\nDone. Normalized {count} files into: {OUTPUT_DIR}")