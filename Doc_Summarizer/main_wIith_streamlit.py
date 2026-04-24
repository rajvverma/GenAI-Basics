import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

# Load env
load_dotenv()

# Initialize model
model = init_chat_model("gpt-4.1-mini-2025-04-14")

# Prompt (UNCHANGED)
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an intelligent information extraction assistant.

Your task is to read the given paragraph and extract the most important and relevant information.

Focus on identifying:
- Title / Name (if available)
- Type (movie, book, person, event, etc.)
- Release year or date
- Director / Creator
- Main cast or key people involved
- Ratings (if mentioned)
- Key concepts or themes
- Important events or milestones
- Any other notable facts

Instructions:
- Only extract information that is explicitly present in the text.
- Do NOT assume or hallucinate missing data.
- Keep the output clean, structured, and easy to read.
- Use bullet points or sections.
- Do NOT return JSON.
- Do NOT add extra explanations.

Format your response like this:

Title: 
Type: 
Release Date / Year: 
Director / Creator: 
Cast / Key People: 
Ratings: 
Key Concepts / Themes: 
Important Events: 
Other Notable Information: 

If any field is not available, write: Not mentioned
"""),
    ("human",
""" Extract inofrmation from this paragraph{input_text}""")
])

# ---------------- UI ---------------- #

st.set_page_config(page_title="Doc Info Extractor", page_icon="📄")

st.title("📄 Information Extractor")
st.write("Paste your paragraph below and extract important details.")

# Input box (replaces input())
para = st.text_area("Enter your Paragraph:", height=200)

# Button
if st.button("Extract Information"):
    if para.strip() == "":
        st.warning("Please enter some text.")
    else:
        with st.spinner("Extracting..."):
            final_prompt = prompt.invoke({"input_text": para})
            response = model.invoke(final_prompt)

        st.subheader("📌 Extracted Information")
        st.text(response.content)
