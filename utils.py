# utils.py

import os
from datetime import datetime

from dotenv import load_dotenv
from docx import Document
from langchain_google_genai import ChatGoogleGenerativeAI

# -------------------------------------------------
# Load Environment Variables
# -------------------------------------------------

load_dotenv()

# -------------------------------------------------
# Initialize Gemini
# -------------------------------------------------

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.3,

)

# -------------------------------------------------
# Generic LLM Call
# -------------------------------------------------

def call_llm(prompt: str) -> str:
    """
    Sends a prompt to Gemini and returns the generated text.
    """

    try:
        response = llm.invoke(prompt)
        return response.content

    except Exception as e:
        raise RuntimeError(f"LLM Error: {str(e)}")


# -------------------------------------------------
# DOCX Generator
# -------------------------------------------------

def generate_docx(content: str) -> str:
    """
    Creates a professional Word document and
    returns its file path.
    """

    os.makedirs("outputs", exist_ok=True)

    filename = (
        f"outputs/report_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    )

    document = Document()

    document.add_heading("AI Generated Report", level=1)

    document.add_paragraph(content)

    document.save(filename)

    return filename