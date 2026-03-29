from __future__ import annotations

import argparse
from datetime import datetime
import os
import sys

from bob_the_resume_builder import brain
from bob_the_resume_builder.file_conversion_helper import convert_pdf_to_markdown

def main() -> int:
    parser = argparse.ArgumentParser(description="Bob the Resume Builder")
    parser.add_argument("--input", "-i", help="Path to the input resume file")
    parser.add_argument("--job-description", "-j", required=True, help="Path to the job description file")
    parser.add_argument("--analyze", "-a", action="store_true", help="Analyze the resume against the job description")
    parser.add_argument("--generate", "-g", action="store_true", help="Generate an adapted resume")

    args = parser.parse_args()
    
    # Setup Output Directory
    date_folder = datetime.now().strftime('%Y-%m-%d')
    output_dir = os.path.join("generated", date_folder)
    os.makedirs(output_dir, exist_ok=True)     

    if not args.analyze and not args.generate:
        raise ValueError("No action specified. Use -a to analyze or -g to generate.")

    if args.analyze:
        if not args.input:
            raise ValueError("Error: You must provide an input resume (-i) to perform an analysis.")
        analysis_report = brain.analyze_resume(args.input, args.job_description, output_dir)
        
    if args.generate:
        brain.build_resume(args.job_description, output_dir)

    return 0

if __name__ == "__main__":
    sys.exit(main())