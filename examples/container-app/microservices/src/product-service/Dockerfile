FROM python:3.15-slim

WORKDIR /app

COPY requirements.txt .
ARG PYTHON_PACKAGE_INDEX=https://pypi.org/simple
RUN pip install --no-cache-dir --index-url "$PYTHON_PACKAGE_INDEX" -r requirements.txt

COPY main.py .

RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "--timeout", "60", "main:app"]
