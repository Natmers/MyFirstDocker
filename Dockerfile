FROM python:3.12-slim
LABEL authors="YarYath"

WORKDIR /app

COPY main.py .

EXPOSE 8080

CMD ["python", "main.py"]