# JSON API Demo

A minimal FastAPI backend with two JSON endpoints.

## Project structure

```
json-api-demo/
├── main.py              # FastAPI app with /hello and /time
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## Endpoints

| Method | Path | Returns |
|--------|------|---------|
| GET | `/hello` | `{"message": "Hello, World!"}` |
| GET | `/time` | `{"time": "2026-07-10T15:27:12.368547"}` |

## Run locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Server starts at `http://localhost:8000`. Open `/docs` for the interactive Swagger UI.

## Run with curl

```bash
curl http://localhost:8000/hello
curl http://localhost:8000/time
```
