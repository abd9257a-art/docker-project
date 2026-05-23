<<<<<<< HEAD
FROM python:3.11-slim
=======
FROM python:3.11-slim as builder
>>>>>>> edcb24ef639dd0fba53d140ced1c602f00780193

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

<<<<<<< HEAD
=======
FROM python:3.11-slim

WORKDIR /app

COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

>>>>>>> edcb24ef639dd0fba53d140ced1c602f00780193
COPY app.py .

CMD ["python", "app.py"]
