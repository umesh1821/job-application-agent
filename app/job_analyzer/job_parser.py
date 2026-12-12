
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from app.job_analyzer.job_schema import JobData


# Initialize local Ollama model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)


# Job description extraction prompt

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert Job Description Information Extractor.

        Extract ALL available information from the job description.

        IMPORTANT RULES:

        1. Do not skip information that is explicitly mentioned.
        2. Never invent information.
        3. If a field is not mentioned, return an empty string or empty list.
        4. Extract every required skill as an individual item.
        5. Extract every preferred skill as an individual item.
        6. Do not confuse required skills with preferred skills.
        7. Extract experience exactly as written.
        8. Extract all responsibilities as separate list items.
        9. Extract all qualifications as separate list items.
        10. Extract application method if available.

        FIELD EXTRACTION GUIDE:

        company:
        Extract company name.

        job_title:
        Extract job position.

        experience_required:
        Extract required experience, for example "1-2 years".

        location:
        Extract job location.

        employment_type:
        Extract full-time, part-time, internship, contract, etc.

        salary:
        Extract salary or salary range.

        requirements.required_skills:
        Extract all skills under Required Skills.

        requirements.preferred_skills:
        Extract all skills under Preferred Skills.

        responsibilities:
        Extract every responsibility.

        qualifications:
        Extract education and qualification requirements.

        application_method:
        Extract how candidates should apply.
        """
    ),
    (
        "human",
        """
        Read the complete job description carefully.

        Extract all the fields defined in the output schema.

        JOB DESCRIPTION:

        {job_description}
        """
    )
])



# Enable structured output
structured_llm = llm.with_structured_output(JobData)

job_chain = prompt | structured_llm


def analyze_job_description(job_description: str) -> JobData:

    return job_chain.invoke({
        "job_description": job_description
    })
