FROM python:3.14-slim

WORKDIR /app

COPY menu.py orders.py database.py main.py ./

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

CMD ["python", "main.py"]

