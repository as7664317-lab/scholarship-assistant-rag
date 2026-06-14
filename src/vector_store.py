#Loading Libraries
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from combined_documents import chunks

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small")

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db")

print("Vector DB Created Successfully")
print("Total Chunks:", len(chunks))