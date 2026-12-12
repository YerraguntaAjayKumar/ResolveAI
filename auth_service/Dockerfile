FROM python:3.12-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PIP_DEFAULT_TIMEOUT=120
ENV PIP_RETRIES=10

COPY auth_service/requirements.txt requirements.txt

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY auth_service/ auth_service/

EXPOSE 8001

CMD ["python", "-m", "uvicorn", "auth_service.main:app", "--host", "0.0.0.0", "--port", "8001"]
