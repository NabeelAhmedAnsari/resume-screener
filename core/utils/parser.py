# core/utils/parser.py

import os
import re
import fitz        # PyMuPDF
import docx        # python-docx


def clean_text(text: str) -> str:
    text = re.sub(r'\s+', ' ', text)           # collapse whitespace/newlines
    text = re.sub(r'[^\x00-\x7F]+', ' ', text) # remove non-ASCII junk
    return text.strip()


def extract_text_from_pdf(file_path: str) -> str:
    text = []
    doc = fitz.open(file_path)
    for page in doc:
        blocks = page.get_text("blocks")
        blocks.sort(key=lambda b: (b[1], b[0]))  # sort top→bottom, left→right
        for block in blocks:
            text.append(block[4])                 # block[4] is the text string
    doc.close()
    return "\n".join(text)


def extract_text_from_docx(file_path: str) -> str:
    doc = docx.Document(file_path)
    text = []

    # extract paragraphs
    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text.strip())

    # extract tables (many resumes use tables for skills/experience layout)
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text.append(cell.text.strip())

    return "\n".join(text)


def extract_text(file_path: str) -> str:
    """Main entry point — call this from your Django view."""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.pdf':
        raw = extract_text_from_pdf(file_path)
    elif ext == '.docx':
        raw = extract_text_from_docx(file_path)
    else:
        return ""  # unsupported format

    return clean_text(raw)