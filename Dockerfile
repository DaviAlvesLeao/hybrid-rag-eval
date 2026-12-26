FROM python:3.11-slim
WORKDIR /app
ENV PIP_NO_CACHE_DIR=1 PYTHONUNBUFFERED=1 HF_HOME=/models
COPY pyproject.toml README.md ./
COPY src ./src
COPY ui ./ui
RUN pip install --extra-index-url https://download.pytorch.org/whl/cpu ".[ml,ui]"
EXPOSE 8000
CMD ["uvicorn", "hybrid_rag.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
