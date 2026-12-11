FROM python:3.14.4-slim-trixie@sha256:2ca02f32b4d9d893863367ce07ec1972819f476dd38d8612f2a9cb6a41cbb727

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=10000 \
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
WORKDIR /opt/kanglens

COPY app/backend/requirements.txt app/backend/requirements.txt
RUN python -m pip install --no-cache-dir --only-binary=:all: -r app/backend/requirements.txt \
    && python -m pip check

COPY app/backend/api.py app/backend/kanglens.py app/backend/screening.py app/backend/metrics.json app/backend/MODEL_MANIFEST.json app/backend/
COPY app/frontend/index.html app/frontend/index.html
COPY app/kanglens/ app/kanglens/
COPY deploy/serve.py deploy/serve.py

# The existing loader validates the artifact hash at this path. No weights are copied.
RUN mkdir -p /var/data \
    && chown 10001:10001 /var/data \
    && ln -s /var/data/candidate.joblib app/backend/candidate.joblib

USER 10001:10001
EXPOSE 10000
HEALTHCHECK --interval=15s --timeout=4s --start-period=10s CMD python -c "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:'+os.environ['PORT']+'/healthz', timeout=3).close()"
CMD ["python", "-m", "deploy.serve"]
