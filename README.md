# User Management API

Flask API for user management. It uses MongoDB for storage and JWT for authentication. Routes are versioned under `/api/v1`: auth at `/api/v1/auth` and users at `/api/v1/users`.

## Requirements

- Python 3.13
- MongoDB 7, running locally or through Docker

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` if your MongoDB host, database name, or secrets differ from the example. Then start the API:

```bash
python run.py
```

The server listens on `http://localhost:5000`.

## Documentation

Swagger UI is served at `http://localhost:5000/docs`. It reads the OpenAPI contract in `openapi.yaml`, which is also available at `http://localhost:5000/openapi.yaml`. Add each new endpoint to that file so it shows up in Swagger.

## Environment

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Flask secret key |
| `JWT_SECRET_KEY` | Key used to sign access and refresh tokens |
| `MONGO_URI` | MongoDB connection string |
| `DEBUG` | `true` enables Flask debug mode |

`.env` is loaded at startup and is not committed. `.env.example` lists the expected keys.

## Docker

Docker Compose builds the API and starts MongoDB. Inside Compose, `MONGO_URI` is set to `mongodb://mongo:27017/flaskapi`, so the API reaches the database service instead of `localhost`.

```bash
docker compose up --build
```

The API is on `http://localhost:5000`. MongoDB is on `localhost:27017`.

## Tests

```bash
pytest
```

## Project layout

```
app/
├── config/          # settings loaded from the environment
├── extensions/      # MongoDB, JWT, CORS, and Swagger UI
├── common/          # errors, JSON responses, decorators
├── api/
│   └── v1/          # mounts modules at /api/v1
├── modules/
│   ├── auth/        # /api/v1/auth
│   └── users/       # /api/v1/users
└── utils/           # password hashing and document serialization
openapi.yaml         # OpenAPI contract served at /openapi.yaml
run.py               # local entry point
```
