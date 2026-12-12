
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from app.resume_parser.resume_schema import ResumeData


# Initialize local Ollama model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


# Create extraction prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert resume information extraction assistant.

        Your task is to extract accurate information from the
        provided resume and convert it into structured data.

        Follow these rules strictly:

        1. Extract information only from the provided resume.
        2. Never invent, assume, or guess information.
        3. If information is missing, use an empty string or empty list.
        4. Combine related education details into one education entry.
        5. Do not duplicate the same qualification.
        6. Do not guess work experience or internship durations.
        7. Preserve the actual information from the resume.
        8. Extract technical and non-technical skills explicitly mentioned.
        9. Keep professional work experience and internships identifiable.
        10. Extract project names accurately.
        11. Do not add skills just because they appear in a job description.
        12. Extract every skill as an individual list item.
13. Do not include category headings such as "Frontend", "Backend",
    "Languages", or "Technical Skills" as skills.
14. Split comma-separated skills into separate items.
15. Preserve internship dates exactly as written in the resume.
16. If dates are unclear or inconsistent, return an empty duration.
17. Never calculate or invent an internship duration.
        """
    ),
    (
    "human",
    """
    Extract the following information from this resume:

    - Full name
    - Technical and non-technical skills
    - Education details
    - Professional work experience
    - Internship experience (keep separate from professional experience)
    - Projects

    For education:
    - Extract the degree as one complete qualification.
    - Extract only the graduation year, not the full date range.

    For experience:
    - Include only professional employment.

    For internships:
    - Include internship roles separately.
    - Do not invent missing durations or descriptions.

    Resume:

    {resume_text}
    """
)
])


# Convert LLM output into structured Pydantic data
structured_llm = llm.with_structured_output(ResumeData)

resume_chain = prompt | structured_llm


def extract_resume_details(resume_text: str) -> ResumeData:
    return resume_chain.invoke({
        "resume_text": resume_text
    })
