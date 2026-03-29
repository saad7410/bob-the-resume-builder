#from libformdtopdf import convert_md_to_pdf
from .file_conversion_helper import convert_pdf_to_markdown
from .api import Gen_API

gen_api = Gen_API()

def build_resume(job_description_path: str, output_resume_path: str) -> None:
    """
    Builds a resume to match the job description.
    """
    
    # Step 1: Read the job description
    with open(job_description_path, "r", encoding="utf-8") as f:
        job_description = f.read()

    # Step 3: generate the resume content in Markdown format using the Gen API
    response = gen_api.generate_resume_with_gemini(job_description)
    print("Generated Resume in Markdown Format:")
    print(response)


    # Step 4: Convert the adapted Markdown back to PDF
    # save_as_pdf(response, output_resume_path)

def analyze_resume(input_resume_path: str, job_description_path: str, output_path: str) -> None:
    """
    Analyzes a resume against a job description and provides feedback.
    """
    # Step 1: Convert the input PDF resume to Markdown
    temp_md_path = f"{output_path}.temp.md"
    md_content = convert_pdf_to_markdown(input_resume_path, temp_md_path)
    
    # Step 2: Read the job description
    with open(job_description_path, "r", encoding="utf-8") as f:
        job_description = f.read()

    # Step 3: Analyze the Markdown resume against the job description
    response =gen_api.analyze_resume_with_gemini(md_content, job_description)
    print("Analysis Result:")
    print(response)

    