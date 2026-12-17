import io
import re
import uuid
from typing import Any

import fitz


def clean_one_line(text: str) -> str:
    """Collapse whitespace and remove control characters."""
    text = re.sub(r"\s+", " ", text or "")
    return text.strip()


def validate_pdf(uploaded_file: Any, max_size_mb: float = 5.0) -> tuple[bool, str]:
    if uploaded_file is None:
        return False, "Please upload a PDF resume."

    name = getattr(uploaded_file, "name", "")
    if not name.lower().endswith(".pdf"):
        return False, "Only PDF resumes are accepted."

    size = getattr(uploaded_file, "size", 0)
    if size <= 0:
        return False, "The uploaded PDF is empty."
    if size > max_size_mb * 1024 * 1024:
        return False, f"The PDF exceeds the {max_size_mb:g} MB size limit."
    return True, "PDF file is valid."


def extract_pdf_text(uploaded_file: Any) -> tuple[str, str]:
    """Extract selectable text from a PDF using PyMuPDF."""
    try:
        data = uploaded_file.getvalue()
        document = fitz.open(stream=data, filetype="pdf")
        if document.is_encrypted:
            document.close()
            return "", "The PDF is password-protected. Upload an unlocked copy."

        pages = []
        for page in document:
            pages.append(page.get_text("text"))
        document.close()

        text = clean_one_line("\n".join(pages))
        if len(text) < 40:
            return "", "No readable text was found. Scanned or image-only PDFs are not supported in this release."
        return text, ""
    except Exception as exc:
        return "", f"The PDF could not be read. It may be invalid or damaged. ({type(exc).__name__})"


def create_session(candidate_name: str, target_role: str) -> dict[str, Any]:
    return {
        "session_id": uuid.uuid4().hex[:12],
        "candidate_name": candidate_name.strip(),
        "target_role": target_role.strip(),
        "resume_text": "",
        "resume_summary": {},
        "interview_mode": "text",
        "questions": [],
        "answers": [],
        "status": "in_progress",
        "final_result": None,
    }