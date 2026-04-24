# =========================================================
# 📘 WHAT WE LEARNED IN THIS PROJECT
# =========================================================
# 1. How to use ChatPromptTemplate in LangChain
# 2. How to structure prompts using system + human roles
# 3. How to dynamically pass input using variables ({input_text})
# 4. How to connect LLM (OpenAI model) with prompt
# 5. How to build a simple UI using Streamlit
# 6. How to convert CLI-based apps into UI apps

# =========================================================
# 📘 THEORY: WHY WE USE PROMPT TEMPLATE?
# =========================================================
# PromptTemplate / ChatPromptTemplate helps us:
#
# - Create reusable prompts instead of hardcoding strings
# - Maintain consistency in LLM responses
# - Dynamically inject user input (like {input_text})
# - Separate SYSTEM instructions from USER input (important for control)
#
# ChatPromptTemplate is better for chat models because:
# - It supports roles like "system", "human", "assistant"
# - System message defines behavior of AI
# - Human message contains actual query
#
# This improves:
# - Accuracy
# - Structure
# - Control over output
# Written by Raj
# =========================================================



from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = init_chat_model("gpt-4.1-mini-2025-04-14")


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

para = input("Enter your Paragraph: ")

final_prompt = prompt.invoke(
    {"input_text" : para }
)

responce = model.invoke(final_prompt)

print(responce.content)