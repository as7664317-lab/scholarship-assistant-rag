#Loading Libraries
import os
import pandas as pd
from langchain_core.documents import Document
from pdf_extract import load_pdfs
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Function to load documents from Excel file
def load_excel_documents(file_path):

    df = pd.read_excel(file_path)

    documents = []

    for _, row in df.iterrows():

        text = f"""
        Scheme Name: {row['scheme_name']}
        State: {row['state']}
        Category: {row['category']}
        Department: {row['department']}
        Description: {row['description']}
        Eligibility: {row['eligibility']}
        Benefits: {row['benefits']}
        Income Limit: {row['income_limit']}
        Last Date: {row['last_date']}
        Documents Required: {row['documents_required']}
        """

        doc = Document(
            page_content=text,
            metadata={
                "source_portal": "NSP",
                "scheme_name": row["scheme_name"],
                "category": row["category"],
                "state": row["state"],
                "source": row["source"]})

        documents.append(doc)

    return documents


# Loading Excel documents
excel_docs = load_excel_documents("data/SCHOLARSHIPS.xlsx")

print("Total Excel Documents:", len(excel_docs))

print(excel_docs[0].page_content)

#checking metadata of the first document
print(excel_docs[0].metadata)


#Loading the pdf document
pdf_docs = load_pdfs("scheme_pdfs")


#Combining both excel and pdf documents
combined_docs = excel_docs

#Checking the total number of documents
print("Excel Docs:", len(excel_docs))
print("PDF Docs:", len(pdf_docs))
print("Combined Docs:", len(combined_docs))


#Creating chunks of the combined documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50)

chunks = text_splitter.split_documents(combined_docs)

print("Total Chunks:", len(chunks))

#Checking first chunk
print(chunks[0].page_content[:500])

#Checking metadata
print(chunks[0].metadata)

