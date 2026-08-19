FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir poetry

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false \
    && poetry install --only main --no-root --no-interaction --no-ansi

COPY app ./app

COPY alembic ./alembic

COPY alembic.ini ./

COPY entrypoint.sh ./

RUN chmod +x entrypoint.sh

EXPOSE 80

CMD ["./entrypoint.sh"]