FROM python:3.15.3-slim-trixie

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates curl g++ unixodbc-dev libgssapi-krb5-2 \
    && curl -fsSL https://packages.microsoft.com/config/debian/13/packages-microsoft-prod.deb \
        -o packages-microsoft-prod.deb \
    && dpkg -i packages-microsoft-prod.deb && rm packages-microsoft-prod.deb \
    && apt-get update \
    && ACCEPT_EULA=Y apt-get install -y --no-install-recommends msodbcsql18 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
ARG PYTHON_PACKAGE_INDEX=https://pypi.org/simple
RUN pip install --no-cache-dir --index-url "${PYTHON_PACKAGE_INDEX}" -r requirements.txt
COPY app.py bootstrap.py sql_errors.py ./
RUN useradd --create-home --uid 10001 appuser
USER appuser
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--timeout", "60", "--access-logfile", "-", "app:app"]
