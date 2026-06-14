#Loading Libraries
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

def get_retriever():

    #Embeddings Model
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    #Creating Vector Store
    db = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    #Creating a similarity retriever
    similarity_retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 5,
            "fetch_k": 20
        }
    )

    return similarity_retriever


# Test Code
if __name__ == "__main__":

    retriever = get_retriever()

    query = "girl scholarship"

    docs = retriever.invoke(query)

    print(f"\nRetrieved {len(docs)} documents\n")

    for i, doc in enumerate(docs, start=1):

        print(f"\n----- Document {i} -----")

        print("Metadata:")
        print(doc.metadata)

        print("\nContent:")
        print(doc.page_content[:1000])

        print("\n" + "=" * 100)

        query = "girl scholarship"

        query = "SC Scholarship"