import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import  load_dotenv

load_dotenv()



model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.6, max_tokens=50)

response  = model.invoke("What is cricket?")


print(response.content)


# import os
# from langchain.chat_models import init_chat_model

# from dotenv import  load_dotenv

# load_dotenv()

# os.environ["GOOGLE_API_KEY"] = "..."

# model = init_chat_model("google_genai:gemini-2.5-flash-lite", temperature=0.6, max_tokens=50)

# response  = model.invoke("What is cricket?")


# print(response.content)
