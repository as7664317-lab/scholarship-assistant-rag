FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONPATH=/app

EXPOSE 8001
EXPOSE 8502

CMD sh -c "uvicorn api.main:app --host 0.0.0.0 --port 8001 & streamlit run UI/app.py --server.address=0.0.0.0 --server.port=8502"