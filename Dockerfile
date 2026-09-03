FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements-docker.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements-docker.txt

RUN mkdir -p /app/logs /app/database

COPY src ./src
COPY data ./data
COPY config ./config
COPY great_expectations ./great_expectations

EXPOSE 8000

CMD ["python", "-m", "src.main"]
