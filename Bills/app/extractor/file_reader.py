import pandas as pd
import pdfplumber
from docx import Document


def extract_text_from_pdf(path: str) -> str:
    """Extract text from PDF using pdfplumber."""
    text = []
    try:
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                content = page.extract_text()
                if content:
                    text.append(content)
    except:
        return ""
    return "\n".join(text)


def extract_text_from_docx(path: str) -> str:
    """Extract text from Word documents."""
    doc = Document(path)
    lines = [p.text for p in doc.paragraphs if p.text]

    for table in doc.tables:
        for row in table.rows:
            lines.append(" | ".join(cell.text for cell in row.cells))

    return "\n".join(lines)


def extract_text_from_csv(path: str) -> str:
    """Extract representative text from CSV."""
    df = pd.read_csv(path, dtype=str)
    lines = [" | ".join(df.columns)]

    for _, row in df.head(5).iterrows():
        lines.append(" | ".join(str(v) for v in row.values))

    return "\n".join(lines)

def is_image_file(path: str) -> bool:
    return path.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff"))


def extract_text_from_file(path: str) -> str:
    """Auto-detect file type and extract text."""
    p = path.lower()

    if p.endswith(".pdf"):
        return extract_text_from_pdf(path)
    if p.endswith(".docx"):
        return extract_text_from_docx(path)
    if p.endswith(".csv"):
        return extract_text_from_csv(path)


    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    except:
        return ""
