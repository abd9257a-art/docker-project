FROM python:3.11-slim

WORKDIR /client

RUN pip install --no-cache-dir requests

COPY client.py .

CMD ["python", "client.py"]
