# API Documentation

## Endpoints

### `GET /api/health`
Returns a status check.

### `POST /api/predict`
Request:
```json
{
  "text": "Your email message here"
}
```
Response:
```json
{
  "label": "spam",
  "confidence": 0.96
}
```

### `POST /api/batch-predict`
Request:
```json
{
  "texts": ["message 1", "message 2"]
}
```
Response:
```json
[
  {"label": "ham", "confidence": null},
  {"label": "spam", "confidence": 0.82}
]
```

### `GET /api/models`
Returns the list of available models.

### `GET /api/stats`
Returns stored metrics and model performance data when available.
