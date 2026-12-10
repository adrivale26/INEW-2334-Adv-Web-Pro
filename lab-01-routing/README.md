## Lab 1: Flask Routing & JSON Payloads
A small Flask REST API that manages a list of fruits. The app focuses on routing basics: HTTP methods, URL parameters, JSON responses and status codes.

## Tech Stack
- Python
- Flask


## Endpoints

| Method | Route | Description | Success | Errors |
|--------|-------|-------------|---------|--------|
| GET | `/api/status` | Health check; returns the status and API version | 200 | none |
| GET | `/api/fruits` | Returns all fruits and a total count | 200 | none |
| GET | `/api/fruits/<sku>` | Returns the fruit matching the given SKU | 200 | 404 if not found |
| POST | `/api/fruits` | Creates a fruit `name` and `price`, the SKU is assigned automatically | 201 | 404 if `name` or `price` is missing |
## Endpoint testing
- Endpoints are tested throught ThunderClient
## Running the App

```bash
python app.py or python3 app.py
```
### Adding an Item <br>
POST  `/api/fruits` <br>
Example Payload: <br>
{"name": "Oranges", "price": 2.25}