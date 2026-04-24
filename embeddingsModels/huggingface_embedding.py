from langchain_community.embeddings import HuggingFaceEmbeddings
from dotenv import  load_dotenv

load_dotenv()



# Load model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

text = "Raj loves to gym and stays fit and healthy"

# Convert text → vector
vector = embeddings.embed_query(text)

print(len(vector))
print(vector[:10])
