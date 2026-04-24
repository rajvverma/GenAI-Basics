# =========================================================
# In this code, we are extracting structured movie data from a paragraph using an LLM.
#
# 🔹 What is Pydantic?
# Pydantic is used to define a fixed data structure (schema).
# Here, the Movie class defines what fields we want (title, year, genre, etc.).
#
# 🔹 What is Parser (PydanticOutputParser)?
# The parser tells the AI to return output in a structured format based on the Pydantic model.
# It also helps convert the AI response into a clean Python object.
#
# 🔹 Why we used them?
# - To avoid random/unstructured AI output
# - To make the response consistent and reliable
# - To easily store/use data in DB, APIs, or pipelines
#
# 🔹 Benefit:
# Instead of messy text → we get clean, structured, usable data
#
# 🔹 Difference from previous PromptTemplate approach:
# - Earlier: We were getting plain text output (manual reading needed)
# - Now: We enforce structure using Pydantic + parser (machine-friendly output)
#
# 👉 In short:
# PromptTemplate = controls how AI responds (format/style)
# Pydantic + Parser = controls structure of output (data schema)
# =========================================================

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

model = init_chat_model("gpt-4.1-mini-2025-04-14")

class Movie(BaseModel):
    tite: str
    release_year: Optional[int]
    genre: List[str]
    Director: Optional[str]
    cast: List[str]
    rating: Optional[int]
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
('system', """
Extract movie informtaion from the paragraph
    {format_instructions}
        """),
        ("human", """{paragraph}""")
])

para = input("Enter your Paragraph: ")

final_prompt = prompt.invoke(
    {"paragraph" : para,
    "format_instructions": parser.get_format_instructions }
)

responce = model.invoke(final_prompt)

print(responce.content)