FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir pytest==9.2.0 \
    && useradd --create-home --uid 1000 shop

WORKDIR /workspace
RUN chown shop:shop /workspace
COPY --chown=shop:shop . /workspace
USER shop

CMD ["pytest", "-q"]
