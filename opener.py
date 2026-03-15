from pathlib import Path
from ebooklib import epub, ITEM_DOCUMENT
from bs4 import BeautifulSoup
import re

INPUT_EPUB = "why_nations_fail.epub"
BOOK_NAME = "why_nations_fail"
OUTPUT_DIR = Path(f"extracted/{BOOK_NAME}")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def clean_text(text: str) -> str:
    text = text.replace("\r", "\n")
    text = re.sub(r"\n\s*\n\s*\n+", "\n\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    return text.strip()

book = epub.read_epub(INPUT_EPUB)

id_to_item = {}
for item in book.get_items():
    if item.get_type() == ITEM_DOCUMENT:
        id_to_item[item.get_id()] = item

chapter_num = 1

for spine_id, _ in book.spine:
    if spine_id == "nav":
        continue

    item = id_to_item.get(spine_id)
    if not item:
        continue

    soup = BeautifulSoup(item.get_body_content(), "html.parser")

    for tag in soup(["script", "style"]):
        tag.decompose()

    text = soup.get_text(separator="\n")
    text = clean_text(text)

    if len(text) < 300:
        continue

    out_path = OUTPUT_DIR / f"{chapter_num:03d}.txt"
    out_path.write_text(text, encoding="utf-8")
    chapter_num += 1

print(f"Saved {chapter_num - 1} ordered sections.")