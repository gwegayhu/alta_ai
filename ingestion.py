"""Document extraction and chunking for the organizational knowledge assistant."""
from io import BytesIO
from pathlib import Path
import csv
from pypdf import PdfReader
from docx import Document
from openpyxl import load_workbook

SUPPORTED = {".pdf", ".docx", ".xlsx", ".csv", ".txt", ".md"}

def supported_file(name):
    return Path(name).suffix.lower() in SUPPORTED

def extract_text(data: bytes, filename: str) -> str:
    ext = Path(filename).suffix.lower()
    if ext == ".pdf":
        reader = PdfReader(BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if ext == ".docx":
        doc = Document(BytesIO(data))
        parts = [p.text for p in doc.paragraphs if p.text.strip()]
        for table in doc.tables:
            for row in table.rows:
                parts.append(" | ".join(cell.text for cell in row.cells))
        return "\n".join(parts)
    if ext == ".xlsx":
        wb = load_workbook(BytesIO(data), read_only=True, data_only=True)
        parts = []
        for ws in wb.worksheets:
            parts.append(f"Sheet: {ws.title}")
            for row in ws.iter_rows(values_only=True):
                values = [str(v) for v in row if v is not None]
                if values:
                    parts.append(" | ".join(values))
        return "\n".join(parts)
    if ext == ".csv":
        text = data.decode("utf-8-sig", errors="replace")
        rows = csv.reader(text.splitlines())
        return "\n".join(" | ".join(row) for row in rows)
    if ext in {".txt", ".md"}:
        return data.decode("utf-8-sig", errors="replace")
    raise ValueError(f"Unsupported file type: {ext}")

def chunk_text(text: str, size: int = 1600, overlap: int = 220):
    text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    chunks, start = [], 0
    while start < len(text):
        end = min(start + size, len(text))
        piece = text[start:end].strip()
        if piece:
            chunks.append({"text": piece, "chunk": len(chunks)})
        if end == len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks

def extract_chunks(data: bytes, filename: str):
    if not supported_file(filename):
        raise ValueError("Unsupported file. Upload PDF, DOCX, XLSX, CSV, TXT, or MD.")
    text = extract_text(data, filename)
    if not text.strip():
        raise ValueError("No readable text found. This may be a scanned PDF; run OCR before uploading.")
    return chunk_text(text)
