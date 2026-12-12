FROM python:3.15.2-slim@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e

WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --disable-pip-version-check --no-cache-dir -r requirements.txt
COPY . .

CMD ["sh", "-ec", "alembic upgrade head && exec uvicorn app.main:create_app --factory --host 0.0.0.0 --reload"]
