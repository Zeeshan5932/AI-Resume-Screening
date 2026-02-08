from langchain.prompts import PromptTemplate


#import llm from backend.core.llm
from core.llm import llm

def extract_keywords(resume_text):
    prompt = PromptTemplate(
        input_variables=["text"],
        template="""
        Extract technical skills, tools, and job-related keywords
        from the resume below as a comma-separated list.

        Resume:
        {text}
        """
    )
    return llm.predict(prompt.format(text=resume_text))
