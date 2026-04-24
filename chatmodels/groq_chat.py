import os
from langchain.chat_models import init_chat_model

from dotenv import  load_dotenv

load_dotenv()



model = init_chat_model("groq:openai/gpt-oss-120b", temperature=0.6, max_tokens=50)

response  = model.invoke("What is cricket?")


print(response.content)


# import os
# # from langchain.chat_models import init_chat_model
# from langchain_groq import ChatGroq

# from dotenv import  load_dotenv

# load_dotenv()



# model = ChatGroq(model = "openai/gpt-oss-120b" temperature=0.6 max_tokens=50)

# response  = model.invoke("What is cricket?")


# print(response.content)
