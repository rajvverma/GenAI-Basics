"""Simple chatbot using ChatGPT via LangChain.
Stores raw messages without roles or context management.
Sends full history every time → high token usage, slower responses.
No memory optimization → not production-ready.
Best suited for basic testing or learning purposes.
"""
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

model = init_chat_model(
    "gpt-4.1-mini-2025-04-14", temperature=0.3, max_tokens=50
)

messages = []

print("--------------------------Welcome to chat and type exit to exit the application ---------------------")
while True:
    
    prompt = input("You: ")
    messages.append(prompt)
    if prompt == "exit":
        break

    response = model.invoke(messages)
    messages.append(response.content)

    print("Bot :", response.content)

print(messages)

