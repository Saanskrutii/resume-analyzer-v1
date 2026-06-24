# ==========================================
# Resume Analyzer V1
# ==========================================
#
# Concepts Used:
# ✅ LangChain
# ✅ Gemini
# ✅ PromptTemplate
# ✅ Pydantic
# ✅ Structured Output
#
# Flow:
#
# Hardcoded Resume
#        ↓
# Prompt Template
#        ↓
# Gemini
#        ↓
# Structured Output
#        ↓
# Print Skills, Strengths, Next Topics
#
# ==========================================

import os
from dotenv import load_dotenv

from typing import List
from pydantic import BaseModel

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate


# ==========================================
# Load API Key From .env
# ==========================================

load_dotenv()


# ==========================================
# Connect LangChain To Gemini
# ==========================================
#
# Normally with Gemini SDK we use:
#
# model.generate_content(...)
#
# In LangChain we use:
#
# llm.invoke(...)
#
# ==========================================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY")
)


# ==========================================
# Structured Output Using Pydantic
# ==========================================
#
# We want Gemini to return:
#
# Skills
# Strengths
# Next Topics
#
# instead of one big paragraph.
#
# ==========================================

class ResumeAnalysis(BaseModel):
    skills: List[str]
    strengths: List[str]
    next_topics: List[str]


# ==========================================
# Attach Structure To Gemini
# ==========================================
#
# Without this:
# Gemini returns normal text.
#
# With this:
# Gemini tries to return data matching
# ResumeAnalysis.
#
# ==========================================

structured_llm = llm.with_structured_output(
    ResumeAnalysis
)


# ==========================================
# Prompt Template
# ==========================================
#
# Think of PromptTemplate as a blueprint.
#
# {resume}
#
# is a placeholder.
#
# Later we fill it using:
#
# prompt.format(...)
#
# ==========================================

prompt = PromptTemplate(
    template="""
You are an AI Career Mentor.

Analyze the following resume:

{resume}

Return:

1. Skills
2. Strengths
3. Next Topics To Learn
""",
    input_variables=["resume"]
)


# ==========================================
# Hardcoded Resume
# ==========================================
#
# Later this can come from:
#
# - User Input
# - PDF
# - FastAPI Request
#
# For now we keep it simple.
#
# ==========================================

resume_text = """
Python
FastAPI
Gemini
ChromaDB
RAG
"""


# ==========================================
# Fill The Prompt Template
# ==========================================
#
# Before:
#
# Analyze the following resume:
#
# {resume}
#
#
# After:
#
# Analyze the following resume:
#
# Python
# FastAPI
# Gemini
# ChromaDB
# RAG
#
# ==========================================

formatted_prompt = prompt.format(
    resume=resume_text
)


print("\n========== GENERATED PROMPT ==========\n")
print(formatted_prompt)


# ==========================================
# Send Prompt To Gemini
# ==========================================

result = structured_llm.invoke(
    formatted_prompt
)


# ==========================================
# Print Results
# ==========================================

print("\n========== ANALYSIS ==========\n")

print("Skills:")
print(result.skills)

print("\nStrengths:")
print(result.strengths)

print("\nNext Topics:")
print(result.next_topics)