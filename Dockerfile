FROM python:3.14-slim

WORKDIR /app

RUN apt-get update && apt-get install -y fonts-dejavu-core

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENV PORT=5000

EXPOSE 5000

CMD ["python", "app.py"]
