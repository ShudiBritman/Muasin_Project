FROM python:3.11-slim

WORKDIR /app

COPY ttl_service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ttl_service/app/ .
COPY shared/ ./shared/

ENV PYTHONPATH="/app"

CMD ["python", "main.py"]