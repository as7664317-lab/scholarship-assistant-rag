# RAG Chain Implementation for Scholarship Assistant

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from src.retriever import get_retriever

load_dotenv()

chat_history = []


# Function to load the LLM
def load_llm():

    return ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.2)

# Function to get response from the RAG chain
def get_response(user_query):

    retriever = get_retriever()

    docs = retriever.invoke(
        f"Scholarship for {user_query}")

    if len(docs) == 0:
        return "No scholarship data found."

    context = ""
    citations = []

    for i, doc in enumerate(docs, start=1):

        source = doc.metadata.get(
            "source",
            "Unknown")

        scheme_name = doc.metadata.get(
            "scheme_name",
            "Unknown Scheme")

        citations.append(
            f"[CITATION {i}] {scheme_name} | {source}")

        context += f"""
[CITATION {i}]
Scheme Name: {scheme_name}
Source: {source}

{doc.page_content}

"""

    history = "\n".join(chat_history[-6:])

    system_prompt = f"""
You are a knowledgeable scholarship assistant.

IMPORTANT RULES:

1. Answer ONLY from the retrieved context.
2. Never make up scholarship information.
3. If multiple scholarships are found, list the top matching scholarships.
4. Mention:
   - Scholarship Name
   - Eligibility
   - Benefits
   - Income Limit
   - Documents Required
   - Source
5. Use citations whenever possible.
6. Reply in the same language as the user.
7. Stay strictly within scholarship-related topics.

Conversation History:
{history}

Retrieved Context:
{context}
"""

    user_prompt = f"""
Student Question:

{user_query}

Instructions:

- List top matching scholarships.
- Use bullet points.
- Mention eligibility.
- Mention benefits.
- Mention income limit.
- Mention required documents.
- Mention source.
- End with the next step the student should take.
"""

    final_prompt = f"""
{system_prompt}

{user_prompt}
"""

    llm = load_llm()

    response = llm.invoke(final_prompt)

    answer = response.content

    chat_history.append(
        f"User: {user_query}")

    chat_history.append(
        f"Assistant: {answer}")

    citation_text = "\n".join(citations)

    final_answer = f"""
{answer}

Sources:
{citation_text}
"""

    return final_answer


if __name__ == "__main__":

    while True:

        query = input("\nAsk Question: ")

        if query.lower() == "exit":
            break

        answer = get_response(query)

        print("\nAnswer:\n")

        print(answer)