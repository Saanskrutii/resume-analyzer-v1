# Resume Analyzer V1

A beginner-friendly AI-powered Resume Analyzer built using **LangChain**, **Google Gemini**, **Prompt Templates**, **Pydantic**, and **Structured Output**.

This project analyzes a resume and identifies:

- Skills
- Strengths
- Recommended Next Learning Topics

---

## 🚀 Features

- Gemini Integration using LangChain
- Prompt Templates
- Structured Output
- Pydantic Models
- Resume Skill Extraction
- AI-Powered Career Guidance

---

## 🛠️ Tech Stack

- Python
- LangChain
- Google Gemini
- Pydantic
- Python Dotenv

---

## 📖 Concepts Learned

### 1. Prompt Templates

Prompt templates act as reusable blueprints for prompts.

Example:

```python
prompt = PromptTemplate(
    template="Explain {topic} in simple words",
    input_variables=["topic"]
)
```

---

### 2. Structured Output

Instead of receiving a long paragraph from the LLM, we force the response into a structured format.

Example:

```python
{
    "skills": [...],
    "strengths": [...],
    "next_topics": [...]
}
```

---

### 3. Pydantic

Pydantic defines and validates the expected structure of the output.

Example:

```python
class ResumeAnalysis(BaseModel):
    skills: List[str]
    strengths: List[str]
    next_topics: List[str]
```

---

## 🔄 Project Workflow

```text
Resume Text
      ↓
Prompt Template
      ↓
Gemini
      ↓
Structured Output
      ↓
Pydantic Validation
      ↓
Final Analysis
```

---

## 📂 Project Structure

```text
resume_analyzer_v1/

│
├── main.py
├── README.md
├── .gitignore
├── pyproject.toml
├── uv.lock
└── .env
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <repository-url>
cd resume_analyzer_v1
```

### Create Virtual Environment

```bash
python3 -m venv .venv
```

### Activate Virtual Environment

Mac/Linux

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install langchain
pip install langchain-google-genai
pip install python-dotenv
pip install pydantic
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## ▶️ Run The Project

```bash
python main.py
```

---

## 📌 Sample Input

```text
Python
FastAPI
Gemini
ChromaDB
RAG
```

---

## 📌 Sample Output

```python
Skills:
['Python', 'FastAPI', 'Gemini', 'ChromaDB', 'RAG']

Strengths:
[
 'AI Application Development',
 'Backend API Development',
 'LLM Integration'
]

Next Topics:
[
 'Docker',
 'Kubernetes',
 'Cloud Deployment',
 'MLOps'
]
```

---

## 🎯 Learning Outcomes

Through this project I learned:

- LangChain Basics
- Prompt Templates
- Structured Output
- Pydantic Models
- Gemini Integration
- LLM Application Development

---

## 🏆 Project Status

✅ LangChain Integrated

✅ Gemini Connected

✅ Prompt Templates Implemented

✅ Structured Output Implemented

✅ Resume Analysis Working

---

## 👩‍💻 Author

**Sanskruti Gosavi**
