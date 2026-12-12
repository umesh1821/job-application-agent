
from app.resume_parser.parser import extract_resume_text
from app.resume_parser.resume_extractor import extract_resume_details

pdf_path = r"E:\Github repo\job-application-agent\app\data\resumes\resume.pdf"

resume_text = extract_resume_text(pdf_path)

resume_data = extract_resume_details(resume_text)

print(resume_data.model_dump_json(indent=4))
