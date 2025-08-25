FROM python:3.9-slim

RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY app.py /app/
COPY sample.mp4 /app/

RUN mkdir -p /app/output

RUN pip install opencv-python==4.8.0

CMD ["python", "app.py"]