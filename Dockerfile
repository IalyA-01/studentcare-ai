FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

RUN useradd -m -u 1000 user
USER user
WORKDIR /home/user/app

COPY --chown=user:user requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=user:user scripts/ ./scripts/
RUN python scripts/download_model.py && rm -rf /home/user/.cache/huggingface

COPY --chown=user:user app/ ./app/
ENV HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
ENV PORT=10000
EXPOSE 10000
CMD ["/bin/sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}"]
