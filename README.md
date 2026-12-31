# Live Air Threat Monitor

A real-time air threat news monitoring system that collects updates from an external API, processes and stores them, and broadcasts new events to connected clients through WebSockets.

## Architecture

```mermaid
flowchart TD
    A[External News API] --> B[Python Polling Service]
    B --> C[RabbitMQ]
    C --> D[Celery Worker]
    D --> E[PostgreSQL]
    D --> F[Redis Pub/Sub]
    F --> G[Redis Listener]
    G --> H[WebSocket Manager]
    H --> I[Connected Clients]
    D -. Failed messages .-> J[Dead Letter Queue]
```

### How it works

1. **Data Collection** — A Python service periodically fetches news from the external API.
2. **Message Queue** — New events are sent to RabbitMQ for asynchronous processing.
3. **Background Processing** — Celery workers validate incoming data and store it in PostgreSQL.
4. **Duplicate Prevention** — SHA-256 hashes are used to identify duplicate news events.
5. **Real-time Notifications** — Redis Pub/Sub distributes newly processed events to the API service.
6. **WebSocket Broadcasting** — FastAPI broadcasts updates to connected clients.
7. **Dead Letter Queue** — Failed messages are routed to a separate queue for inspection.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | REST API and WebSocket server |
| WebSocket | Real-time communication |
| PostgreSQL | Persistent data storage |
| SQLAlchemy | Database ORM |
| Alembic | Database migrations |
| RabbitMQ | Message broker |
| Celery | Asynchronous task processing |
| Redis | Pub/Sub messaging |
| Docker Compose | Container orchestration |

## Project Structure

```text
.
├── main.py              # News collection service
├── news_api.py          # External API integration
├── api.py               # FastAPI application
├── tasks.py             # Celery tasks
├── celery_app.py        # Celery configuration
├── database.py          # Database connection
├── models.py            # SQLAlchemy models
├── schemas.py           # Pydantic schemas
├── redis_manager.py     # Redis configuration
├── redis_listener.py    # Redis Pub/Sub listener
├── websocket_manager.py # WebSocket connection manager
├── dlq_consumer.py      # Dead Letter Queue consumer
├── monitor.html         # Web monitoring interface
├── Dockerfile
├── compose.yaml
└── .env.example
```

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Rostuslavchuk/live-air-threat-monitor.git
cd live-air-threat-monitor
```

2. Create an environment file:

```bash
cp .env.example .env
```

3. Configure the environment variables in `.env`.

4. Start the services:

```bash
docker compose up --build -d
```

5. Check running containers:

```bash
docker compose ps
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/all/news` | Retrieve stored news |
| WebSocket | `/ws/news` | Receive real-time news updates |
| GET | `/monitor` | Open the live monitoring interface |

## Real-time Monitoring

Open the monitoring interface in your browser:

```text
http://localhost:8000/monitor
```

The interface loads previously stored news and listens for new events through a WebSocket connection.

## Environment Variables

See `.env.example` for the required configuration.

The application uses environment variables for PostgreSQL, RabbitMQ, and Redis connections.

## Preview

![Live Air Threat Monitor](<images/Screenshot 2026-12-31 at 18.54.36.png>)

![Live Air Threat Monitor](<images/Screenshot 2026-12-31 at 19.04.16.png>)


## License

This project is intended for educational and portfolio purposes.
