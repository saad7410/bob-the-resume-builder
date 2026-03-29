import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from .prompts import get_system_prompt 
from .prompt_building_helpers import _get_required_env, _load_truth_json_as_string

class Gen_API:
        """
        API class for Bob the Resume Builder
        """
        def __init__(self):
            load_dotenv()

        def generate_resume_with_gemini(self, job_description: str) -> str:
            
            client = genai.Client()

            source_of_truth = _load_truth_json_as_string()

            system_instruction = get_system_prompt("adapt_resume")
            user_prompt = f"""
            
            <description>
            {job_description}
            </description>
            
            <truth>
            {source_of_truth}
            </truth>
            
            Output the adapted resume in Markdown format.
            """

            print("bob is adapting your resume... 🧠💡")
            try:
                response = client.models.generate_content(
                    model=os.environ.get("GEMINI_MODEL"), 
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=0.3, 
                    )
                )
                return response.text
            
            except Exception as e:
                print(f"API Error: {e}")
                return "Analysis failed due to an API error."
        
        def analyze_resume_with_gemini(self, md_content: str, job_description) -> str:
            """
            Analyzes a Markdown resume against a job description using a prompt file, 
            providing detailed feedback on alignment and areas for improvement.
            """
            
            client = genai.Client()

            system_instruction = get_system_prompt("recruiter_analysis")

            user_prompt = f"""
            <resume>
            {md_content}
            </resume>

            <description>
            {job_description}
            </description>
            
            Provide a comprehensive analysis of the resume's alignment with the job description.
            """

            print("bob is analyzing your resume... 🧠🔍")
            try:
                response = client.models.generate_content(
                    model=os.environ.get("GEMINI_MODEL"), 
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=0.3, 
                    )
                )
                return response.text
            
            except Exception as e:
                print(f"API Error: {e}")
                return "Analysis failed due to an API error."
