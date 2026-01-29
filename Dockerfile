ARG DOCKER_REG=

FROM ${DOCKER_REG}python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install --default-timeout=1000 --no-cache-dir torch --index-url https://download.pytorch.org/whl/cu118

RUN pip install --no-cache-dir -r requirements.txt \
    -i https://mirror-pypi.runflare.com

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]