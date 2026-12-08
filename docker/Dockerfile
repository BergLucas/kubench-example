FROM python:3.12-slim AS base

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

COPY entrypoint.py /opt/entrypoint.py

ENTRYPOINT ["python", "/opt/entrypoint.py"]

FROM base AS stdlib

COPY json_parser.py /opt/json_parser.py

FROM base AS orjson

RUN pip install --no-cache-dir orjson

COPY orjson_parser.py /opt/json_parser.py
