FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir groq pydantic streamlit python-dotenv pytest flake8

COPY app/ ./app/

EXPOSE 8501

ENV GROQ_API_KEY=""

CMD ["streamlit", "run", "app/main.py", "--server.port=8501", "--server.address=0.0.0.0"]