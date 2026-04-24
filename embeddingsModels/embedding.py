from langchain_openai import OpenAIEmbeddings
from dotenv import  load_dotenv

load_dotenv()


embeddings =  OpenAIEmbeddings(
    model = "text-embedding-3-large",
    dimensions=80

)

text = "Raj loves to gym and he is very fit and healthy in each and every way internally and externally."

documents = [
    "Whey protein helps in muscle recovery",
    "Creatine increases strength",
    "Python is used in data engineering",
    "LangChain helps build AI applications"
]

doc_vector = embeddings.embed_documents(documents)

vector = embeddings.embed_query(text)

print("Documents",doc_vector[:10])
print("Documents", len(doc_vector))

print("text", vector[:10])
print("text", len(vector))