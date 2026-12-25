# Security and local integration testing

This is an academic prototype, not a multi-tenant production service. Keep it on a trusted local device and use synthetic or authorized source files only.

- Create fresh development credentials with `python scripts/create_dev_env.py`. The script refuses to overwrite an existing `.env`. Alternatively copy `.env.example` and replace every placeholder, keeping the PostgreSQL password identical in `POSTGRES_PASSWORD` and `POSTGRES_DSN` (URL-encode it in the DSN if necessary).
- Existing persistent PostgreSQL volumes retain their initialized password. If migrating an existing deployment, update the database role password and DSN together; do not delete volumes containing useful data.
- MinIO, PostgreSQL, API and web host ports bind to loopback by default. Do not expose or forward them publicly without authentication, authorization, TLS and deployment-specific hardening. The application has no verified per-user access control.
- A previously tracked archive `.env` and, where present, runtime upload files have been removed from the current branch. Older Git commits still contain those files; revoke/rotate any real credentials and assess uploaded data exposure. No history was rewritten.
- Never upload private or personal source code without authorization. Do not commit real `.env` files or runtime uploads. The legacy archive is not included in Docker build contexts.

## Integration test

From the repository root, on a disposable local environment with Docker Compose:

```bash
python scripts/create_dev_env.py
docker compose config --quiet
docker compose up -d --build
python -m unittest discover -s backend/tests -v
python scripts/integration_smoke.py
docker compose down
```

The test uses two temporary identical synthetic source files, checks the Nginx web route, API readiness, scan completion, pair score, and retrieved file contents. It exercises the configured Kafka workers, PostgreSQL and MinIO. The CI workflow uses a fresh disposable stack and removes its test volumes. Do not run a destructive volume cleanup against an existing deployment. This is not a load test, penetration test or model-accuracy benchmark.

## MinIO image availability

The upstream Docker Hub images stopped being downloadable. The Compose stack builds the pinned official MinIO community server and client source releases using `infra/minio/Dockerfile`. The source project was archived in 2026; these versions are not a currently maintained storage solution and are limited to local academic evaluation. A production migration to maintained S3-compatible storage requires separate compatibility and data-migration review.
