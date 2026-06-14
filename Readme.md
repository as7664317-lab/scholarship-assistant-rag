# Scholarship Assistant

Scholarship Assistant is a RAG (Retrieval Augmented Generation) based chatbot that helps users get information about different government scholarship schemes through a simple chat interface.

## Why I Built This Project

The idea for this project came from a conversation with one of my friend. She wanted to know whether there are any government scholarships available for students and where she could find reliable information about them.

While looking into this, I realized that scholarship information is spread across multiple government websites and portals. Students often have to visit different websites to check eligibility, benefits, required documents and application details.

To solve this problem, I decided to build Scholarship Assistant, which brings scholarship information from multiple government schemes into a single platform and allows users to ask questions in natural language.

## Data Collection

For this project, I manually collected scholarship information from official government scholarship websites and portals.

The dataset includes:

* Scholarship Name
* Eligibility Criteria
* Benefits
* Income Limits
* Required Documents
* Application Information

After collecting the data, I cleaned and structured it for retrieval using ChromaDB.

## Features

* Scholarship question answering
* RAG based retrieval system
* Information from multiple scholarship schemes
* ChromaDB vector database
* FastAPI backend
* Streamlit frontend
* Docker support
* AWS EC2 deployment

## Technologies Used

* Python
* LangChain
* OpenAI
* ChromaDB
* FastAPI
* Streamlit
* Docker
* AWS EC2

## Project Structure

```text
api/
UI/
data/
vectorstore/
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key
```

Start FastAPI:

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8001
```

Start Streamlit:

```bash
streamlit run UI/app.py
```

## Docker

Build Docker image:

```bash
docker build -t scholarship-assistant .
```

Run Docker container:

```bash
docker run -d -p 8001:8001 -p 8502:8502 --env-file .env scholarship-assistant
```

## Deployment

The application was containerized using Docker and deployed on AWS EC2.

## What I Learned

While building this project, I learned:

* RAG pipeline development
* Working with vector databases
* FastAPI integration
* Streamlit application development
* Docker containerization
* AWS EC2 deployment

## Future Improvements

* Add guardrails for unrelated queries
* Improve retrieval accuracy
* Add support for more scholarship schemes
* Automate data collection from government websites

```
```
