FROM python:3.9-slim

WORKDIR /app

RUN pip install paho-mqtt

COPY slave.py .

CMD ["python", "slave.py"]
