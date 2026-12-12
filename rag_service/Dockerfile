FROM python:3.12-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=10
ENV HF_HOME=/models

COPY rag_service/requirements.txt requirements.txt

RUN python -m pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY rag_service/ rag_service/
COPY knowledge_base/ knowledge_base/

EXPOSE 8002

CMD ["python", "-m", "uvicorn", "rag_service.main:app", "--host", "0.0.0.0", "--port", "8002"]
