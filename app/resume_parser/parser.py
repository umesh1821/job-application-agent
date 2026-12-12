from pathlib import Path
from pypdf import PdfReader

def extract_resume_text(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    return resume_text


if __name__ == "__main__":

    pdf_path = Path(
        r"E:\Github repo\job-application-agent\app\data\resumes\resume.pdf"
    )

    if pdf_path.exists():
        text = extract_resume_text(str(pdf_path))
        print(text)
    else:
        print("Resume PDF not found:", pdf_path)