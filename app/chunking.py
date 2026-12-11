"""Split policy markdown into heading sections and overlapping word windows."""


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Group markdown lines by '## ' headings, ignoring standalone '# Title' lines."""
    sections: list[tuple[str, list[str]]] = [("Overview", [])]
    for raw in markdown.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            sections.append((line[3:].strip() or "Overview", []))
        elif not line.startswith("# "):
            sections[-1][1].append(line)
    return [
        (title, " ".join(" ".join(body).split()))
        for title, body in sections
        if " ".join(body).strip()
    ]


def split_words(text: str, max_words: int = 120, overlap: int = 20) -> list[str]:
    """Split text into overlapping word windows so facts across edges are preserved."""
    if overlap >= max_words:
        raise ValueError("overlap must be smaller than max_words")
    words = text.split()
    pieces: list[str] = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start : start + max_words]))
        if start + max_words >= len(words):
            break
        start += max_words - overlap
    return pieces


def chunk_document(markdown: str, max_words: int = 120) -> list[tuple[str, str]]:
    """Return (section, text) chunks ready for embedding and citation."""
    overlap = min(20, max_words // 4) if max_words > 1 else 0
    return [
        (section, piece)
        for section, body in split_sections(markdown)
        for piece in split_words(body, max_words=max_words, overlap=overlap)
    ]
