FROM python:3.14-slim

WORKDIR /atleastonce/

RUN apt-get update \
    && apt-get install --no-install-recommends --yes make \
    && apt-get clean

COPY pyproject.toml uv.lock ./

RUN python -m pip install --no-cache-dir uv==0.14.0 \
    && uv sync --frozen --group dev --no-install-project

COPY ./ ./

RUN uv sync --frozen --group dev

ENTRYPOINT ["python"]
CMD ["--version"]
