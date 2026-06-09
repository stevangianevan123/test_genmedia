# Apache Superset - Docker Local Setup (in apache_superset/)

Prerequisites:
- Docker and Docker Compose installed

Quick start:

1. Copy environment template and edit secrets:

```bash
cd apache_superset
cp .env.example .env
# edit .env to change passwords and secret
```

2. Build and run:

```bash
docker compose up --build
```

3. Open Superset: http://localhost:8088
   - Login with credentials from `.env` (`SUPERSET_ADMIN_USERNAME` / `SUPERSET_ADMIN_PASSWORD`)
