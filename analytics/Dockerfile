FROM python:3.11-slim

WORKDIR /app

COPY analytics/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY analytics/app/ .
COPY shared/logger ./shared/logger

ENV PYTHONPATH="/app"

CMD ["python", "main.py"]