FROM python:3.15-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
ARG PYTHON_PACKAGE_INDEX=https://pypi.org/simple
RUN pip install --no-cache-dir --index-url "$PYTHON_PACKAGE_INDEX" -r requirements.txt

# Copy application code
COPY app.py .

RUN useradd --create-home appuser
USER appuser

# Expose port
EXPOSE 8000

# Run with gunicorn for production
# One worker is intentional: this teaching sample uses a process-local dictionary.
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--timeout", "60", "--access-logfile", "-", "--error-logfile", "-", "app:app"]
