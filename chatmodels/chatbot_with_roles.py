"""Mode-based chatbot using LangChain + ChatGPT.
Uses SystemMessage to define AI personality (Happy, Angry, Sad).
Maintains structured conversation with roles (System, Human, AI).
Provides better context handling than raw message storage.
Still basic implementation → no memory optimization, token control, or production features."""

from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

model = init_chat_model(
    "gpt-4.1-mini-2025-04-14", temperature=0.3, max_tokens=50
)
print("Choose your AI mode")
print("Press 1 for Angry Mode")
print("Press 2 for Funny Mode")
print("Press 3 for Sad Mode")

choice = int(input("Tell your responce:- "))

if choice == 1:
    mode =  "You are an angry AI agent. You respond aggressively and impatiently."
elif choice == 2:
    mode = "You are a very funny AI agent. You respond with humor and jokes."
else:
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."


messages = [SystemMessage(content=mode)

]

print("--------------------------Welcome to chat and type exit to exit the application ---------------------")
while True:
    
    prompt = input("You: ")
    messages.append(HumanMessage(content=prompt))

    if prompt == "exit":
        break

    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))

    print("Bot :", response.content)

print(messages)