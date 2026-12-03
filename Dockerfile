# IP OWNER: ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID: 01010305468
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "main.py"]
