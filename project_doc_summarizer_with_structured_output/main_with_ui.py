import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

# Load environment variables
load_dotenv()

# Initialize model
model = init_chat_model("gpt-4.1-mini-2025-04-14")

# Pydantic model (UNCHANGED)
class Movie(BaseModel):
    tite: str
    release_year: Optional[int]
    genre: List[str]
    Director: Optional[str]
    cast: List[str]
    rating: Optional[int]
    summary: str

# Parser (UNCHANGED)
parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt (UNCHANGED)
prompt = ChatPromptTemplate.from_messages([
    ('system', """
Extract movie informtaion from the paragraph
    {format_instructions}
        """),
    ("human", """{paragraph}""")
])

# ================= UI ================= #

st.set_page_config(page_title="🎬 Movie Info Extractor", page_icon="🎬", layout="centered")

# Header
st.markdown("<h1 style='text-align: center;'>🎬 Movie Information Extractor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Extract structured movie details from any paragraph</p>", unsafe_allow_html=True)

st.divider()

# Input box (replaces input())
para = st.text_area("📥 Enter your Paragraph:", height=200, placeholder="Paste movie description here...")

# Button
if st.button("🚀 Extract Information", use_container_width=True):

    if para.strip() == "":
        st.warning("⚠️ Please enter some text.")
    else:
        with st.spinner("⏳ Extracting structured data..."):

            # Same logic as your original code
            final_prompt = prompt.invoke({
                "paragraph": para,
                "format_instructions": parser.get_format_instructions()
            })

            response = model.invoke(final_prompt)

        st.divider()

        # Output
        st.subheader("📊 Extracted Information")
        st.code(response.content, language="json")
