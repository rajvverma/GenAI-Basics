import os
from langchain.chat_models import init_chat_model
from dotenv import  load_dotenv

load_dotenv()

model = init_chat_model(
    "microsoft/Phi-3-mini-4k-instruct",
    model_provider="huggingface",
    temperature=0.7,
    max_tokens=1024,
)

response  = model.invoke("What are you?")


print(response.content)




# import os
# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import  load_dotenv

# load_dotenv()


# llm = HuggingFaceEndpoint(
#     repo_id="deepseek-ai/DeepSeek-R1",
#     temperature=0.7,
#     max_length=1024,
# )
# model = ChatHuggingFace(llm=llm)


# response  = model.invoke("What are you?")


# print(response.content)
