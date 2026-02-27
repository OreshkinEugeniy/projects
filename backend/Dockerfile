FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN useradd -r -u 10001 appuser

COPY app.py .

EXPOSE 8080

USER 10001

CMD ["python", "app.py"]
