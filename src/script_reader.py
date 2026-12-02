
from pathlib import Path
from io import BytesIO
from docx import Document
import re


def read_txt_file(uploaded_file):
    content = uploaded_file.getvalue()

    for encoding in ["utf-8-sig", "utf-16", "cp1252"]:
        try:
            return content.decode(encoding)
        except UnicodeDecodeError:
            continue

    raise ValueError("Unable to read file. Please use UTF-8 encoding.")


def read_docx_file(uploaded_file):
    document = Document(BytesIO(uploaded_file.getvalue()))
    paragraphs = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()
        if text:
            paragraphs.append(text)

    for table in document.tables:
        for row in table.rows:
            row_text = " | ".join(
                cell.text.strip() for cell in row.cells
            )
            if row_text.strip():
                paragraphs.append(row_text)

    return "\n\n".join(paragraphs)


def clean_script(text):
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")
    text = text.replace("\ufeff", "")

    lines = []

    for line in text.split("\n"):
        cleaned_line = re.sub(r"[ \t]+", " ", line).strip()
        if cleaned_line:
            lines.append(cleaned_line)

    return "\n\n".join(lines)


def count_words(text):
    return len(re.findall(r"\S+", text))


def estimate_duration(word_count, words_per_minute=115):
    if words_per_minute <= 0:
        raise ValueError("Words per minute must be positive.")

    return word_count / words_per_minute


def save_script(text, filename):
    output_folder = Path("data/input_scripts")
    output_folder.mkdir(parents=True, exist_ok=True)

    safe_name = re.sub(
        r"[^a-zA-Z0-9_\-\u0900-\u097F]",
        "_",
        Path(filename).stem
    )

    if not safe_name:
        safe_name = "my_script"

    file_path = output_folder / f"{safe_name}.txt"
    file_path.write_text(text, encoding="utf-8")

    return file_path
