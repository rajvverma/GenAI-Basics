from dotenv import  load_dotenv

from langchain.chat_models import init_chat_model

load_dotenv()


model = init_chat_model("gpt-4.1-mini-2025-04-14", temperature=0.3, max_tokens=50)

response  = model.invoke("What is cricket?")


print(response.content)


# import os
# from langchain_openai import ChatOpenAI
# from dotenv import  load_dotenv
# load_dotenv()



# model = ChatOpenAI(model="gpt-5.2", temperature=0.6,  max_tokens=50)

# response  = model.invoke("What is cricket?")


# print(response.content)