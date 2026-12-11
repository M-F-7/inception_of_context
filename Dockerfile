FROM python:3.12-slim

# Même UID/GID que l'hôte : les fichiers écrits dans demo/ par la patch loop restent à toi
ARG HOST_UID=1000
ARG HOST_GID=1000

ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app

RUN (groupadd -g ${HOST_GID} app || true) \
 && useradd -m -u ${HOST_UID} -g ${HOST_GID} app \
 && mkdir -p /data/chroma /home/app/.cache \
 && chown -R ${HOST_UID}:${HOST_GID} /data /home/app/.cache

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY p1 p1
COPY p2 p2
COPY p3 p3
COPY dashboard dashboard

USER app
EXPOSE 8000
CMD ["uvicorn", "p2.api:app", "--host", "0.0.0.0", "--port", "8000"]
