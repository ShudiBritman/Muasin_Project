FROM python:3.11-slim

WORKDIR /app

COPY processing_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY processing_service/app/ .
COPY shared/ ./shared/

ENV PYTHONPATH="/app"

CMD ["python", "main.py"]