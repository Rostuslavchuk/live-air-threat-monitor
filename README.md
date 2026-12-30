# Live Air Threat Monitor

A real-time air threat monitoring system built with Python, PostgreSQL, and Docker. Collects and stores incoming air threat alerts and allows monitoring the latest events directly from the terminal.

## Getting Started

### 1. Build and start containers

```bash
docker compose up -d --build
```

### 2. Create database tables

Generate a migration:

```bash
docker exec -it app alembic revision --autogenerate -m "Create tables"
```

Apply migrations:

```bash
docker exec -it app alembic upgrade head
```

### 3. Monitor incoming alerts

Run the following command in your terminal to display the latest 10 alerts, refreshing every second:

```bash
while true; do
    clear
    docker exec postgres psql -U postgres -d news_data \
        -c "SELECT regions, message FROM news_data ORDER BY id DESC LIMIT 10;"
    sleep 1
done
```

### 4. Preview

![Live Air Threat Monitor](images/Screenshot%202026-12-30%20at%2016.53.26.png)

![Live Air Threat Monitor](images/Screenshot%202026-12-30%20at%2017.14.06.png)


Press `Ctrl+C` to stop monitoring.

## Tech Stack

- Python
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker & Docker Compose
