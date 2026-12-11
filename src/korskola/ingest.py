from pathlib import Path

RAW_DIR = Path("data/raw")


def read_source(text: str) -> str:
    """Hitta raden 'källa: ...' överst i filen."""
    for line in text.splitlines():
        if line.startswith("källa:"):
            return line.removeprefix("källa:").strip()
    return "okänd"


def split_into_chunks(text: str) -> list[str]:
    """Dela texten vid varje '## '-rubrik."""
    parts = text.split("\n## ")
    return ["## " + part.strip() for part in parts[1:]]


def load_chunks() -> list[dict]:
    chunks = []
    for file in RAW_DIR.glob("*.md"):
        text = file.read_text(encoding="utf-8")
        source = read_source(text)
        for chunk in split_into_chunks(text):
            chunks.append({"text": chunk, "source": source, "file": file.name})
    return chunks


if __name__ == "__main__":
    chunks = load_chunks()
    print(f"Antal chunks: {len(chunks)}")
    print(chunks[0])