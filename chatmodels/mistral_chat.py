# import os
# from langchain.chat_models import init_chat_model

# from dotenv import  load_dotenv

# load_dotenv()



# model = init_chat_model("mistralai:mistral-small-2506",  temperature=0.6, max_tokens=50)

# response  = model.invoke("Who is superman?")


# print(response.content)



import os
from langchain_mistralai import ChatMistralAI

from dotenv import  load_dotenv

load_dotenv()



model = ChatMistralAI(model = "mistral-small-2506", temperature=0.6, max_tokens=50)

response  = model.invoke("write an poem on ai?")


print(response.content)