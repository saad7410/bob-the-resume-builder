from .Prompt_Recruiter_Analysis import get_system_prompt as recruiter_prompt
from .Prompt_Adapt_Resume import get_system_prompt as adapt_prompt

PROMPT_MAP = {
    "recruiter_analysis": recruiter_prompt,
    "adapt_resume": adapt_prompt,
}

def get_system_prompt(prompt_name: str) -> str:
    prompt_func = PROMPT_MAP.get(prompt_name)
    
    if not prompt_func:
        valid_options = ", ".join(PROMPT_MAP.keys())
        raise ValueError(f"Invalid prompt name '{prompt_name}'. Valid options: {valid_options}")
    
    return prompt_func()

__all__ = ["get_system_prompt"]