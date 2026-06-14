#Importing Libraries
import os
from langchain_community.document_loaders import PyMuPDFLoader

#Function to Load PDF File
def load_pdfs(pdf_folder):
    all_docs = []

    for pdf_file in os.listdir(pdf_folder):

        if pdf_file.endswith(".pdf"):

            pdf_path = os.path.join(pdf_folder, pdf_file)

            loader = PyMuPDFLoader(pdf_path)
            docs = loader.load()

            for doc in docs:

                first_line = doc.page_content.split("\n")[0].strip()

                if len(first_line) > 10:
                    doc.metadata["scheme_name"] = first_line
                else:
                    doc.metadata["scheme_name"] = pdf_file.replace(".pdf", "")

                doc.metadata["source_portal"] = "NSP"
                doc.metadata["category"] = "PDF"
                doc.metadata["source"] = pdf_file

            all_docs.extend(docs)

            print(f"Loaded: {pdf_file}")

    return all_docs

#Loading the PDF Data
pdf_folder = "scheme_pdfs"

docs = load_pdfs(pdf_folder)

print(f"Total documents loaded: {len(docs)}")

#Checking the content of the first document
if docs:

    print(docs[0].page_content[:100])

    #Checking the metadata of the first document
    print(docs[0].metadata)