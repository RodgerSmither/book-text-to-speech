from pathlib import Path
import subprocess

INPUT_DIR = Path("normalized_chunks")
OUTPUT_DIR = Path("audio_chunks")
MODEL_PATH = Path("voices/en_US/en_US-lessac-medium.onnx")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

txt_files = sorted(INPUT_DIR.rglob("*.txt"))
print(f"Found {len(txt_files)} text files.")

for txt_file in txt_files:
    rel_path = txt_file.relative_to(INPUT_DIR)
    out_file = (OUTPUT_DIR / rel_path).with_suffix(".wav")
    out_file.parent.mkdir(parents=True, exist_ok=True)

    if out_file.exists():
        print(f"Skipping existing: {rel_path}")
        continue

    text = txt_file.read_text(encoding="utf-8", errors="ignore").strip()
    if not text:
        print(f"Skipping empty file: {rel_path}")
        continue

    print(f"Generating: {rel_path} -> {out_file.name}")

    subprocess.run(
        [
            "piper",
            "--model", str(MODEL_PATH),
            "--output_file", str(out_file),
        ],
        input=text,
        text=True,
        check=True
    )

print("Done.")