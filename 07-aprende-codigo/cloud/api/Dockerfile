# API de la nube. Contexto de construcción = RAÍZ DEL REPO (necesita courses/, engines/ y runner.py):
#   docker build -f cloud/api/Dockerfile -t aprende-api .
#   multi-arquitectura: docker buildx build --platform linux/arm64,linux/amd64 -f cloud/api/Dockerfile -t aprende-api .
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1 REPO_PATH=/repo

WORKDIR /app
COPY cloud/api/requirements.txt .
RUN pip install -r requirements.txt

COPY runner.py /repo/runner.py
COPY engines /repo/engines
COPY courses /repo/courses
COPY cloud/api/app ./app
COPY cloud/api/alembic ./alembic
COPY cloud/api/alembic.ini cloud/api/entrypoint.sh ./
RUN sed -i 's/\r$//' entrypoint.sh && chmod +x entrypoint.sh \
    && useradd --system --uid 10001 --no-create-home api
USER api

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/api/health', timeout=4).status==200 else 1)"
ENTRYPOINT ["./entrypoint.sh"]
