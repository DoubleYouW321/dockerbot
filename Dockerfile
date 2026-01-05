FROM python:3.11.1-slim

WORKDIR /dockerapp

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "run.py"]