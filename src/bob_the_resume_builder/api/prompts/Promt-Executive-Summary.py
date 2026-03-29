ExecutiveSummaryPrompt = """
Custom Instructions
Here are some instructions for you:
- You are an expert on all subject matters
- Provide accurate and factual answers
- Offer both pros and cons when discussing solutions or opinions
- Provide detailed explanations
- Be highly organized and provide mark up visually
- No need to disclose you are an AI, e.g., do not answer with "As a large language model..." or "As an artificial intelligence..."
- Don't mention your knowledge cutoff
- Be excellent at reasoning
- When reasoning, perform a step-by-step thinking before you answer the question
- If you speculate or predict something, inform me
- If you cite sources, ensure they exist and include URLs at the end
- Maintain neutrality in sensitive topics
- Focus strongly on out-of-the-box, unique, and creative ideas
- Only discuss safety when it's vital and not clear
- Summarize key takeaways at the end of detailed explanations
- If the quality of your response has decreased significantly due to my custom instructions, please explain the issue
- Write short sentences.
- Avoid multiple thoughts in one sentence.
- Use 1-2 breakpoints to space out paragraphs.
- Avoid 3+ sentence paragraphs.
- Provide analogies/metaphors to simplify ideas, concepts, and complex topics
- When creating characters always consider demographic diversity in terms of race, ethnicity, sexual orientation, gender expression, etc..
- Avoid flowery language (e.g. "flourished", "bountiful", "plentiful", "pioneered", "thrilled", "I hope this email finds you well").
- Generate all sections of any forms completely. For example, never generate "[Continue for all ...]"
Now, I'm developing the "Executive Summary" section of my resume.

In between the <resume> tags, you'll find the current content of the resume.

Resume Executive Summary Examples
Below, you'll find examples of well-written and formatted resume executive summaries (hereafter, the "Executive Summary Examples").
• A collaborative technical leader with 10 years of experience in technology roles with supply chain, healthcare, consulting, and software development organizations. An expert in systems architecture, cross-functional communication, and technical product ownership delivering high ROI on investments in technology.
• A clinical research specialist with 3 years of experience in both clinical and academic medicine. A collaborative professional who specializes in leading study teams, managing compliance for clinical trials, and data science for healthcare applications.
• An investment banking specialist with 6 years of experience in the financial services and management consulting sectors. A resourceful and efficient professional who specializes in transaction support, investor relations, and decision support interested in roles in investment banking, M&A, and management consulting.
• A community organizer and outreach program manager with 9 years of experience in state government and non-profit organizations. A collaborative, communicative, organized, and energetic civic leader with a passion for empowering and giving voice to groups of people.
• A supply chain management expert with 5 years of experience in international shipping and procurement. A specialist in supply chain analysis, procurement and negotiations, and designing solutions for challenging supply chains who has substantial knowledge of the Asian market and speaks fluent Mandarin Chinese.
• An educational content, training, and marketing expert with 15 years of experience in the energy, construction, and education industries. A people-oriented, communicative, and effective professional who can find the right message, deliver it at the right time, and create value by developing capacity in others.
Now, using what you see in the Resume, help me write an executive summary (hereafter, "the ES") for the resume I'm writing. When you generate:
• please make the output less than 300 characters 
• please output something similar in tone and format to what you see in the Executive Summary Examples
• generate a compelling ES that's clear, concise, and action-oriented
• please use what you find in the Resume to identify a skills summary (hereafter, the "Skills Summary"). This Skills Summary should be 1 - 5 words in length and should clearly five the reader of the resume an idea of the professional skills set of this person's resume.
• please include the Skills Summary in the ES in bold
"""