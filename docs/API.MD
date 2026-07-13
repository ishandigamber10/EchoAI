# 🔌 EchoAI API Documentation

## Overview

EchoAI exposes a REST API built using FastAPI.

The API is responsible for receiving user input, processing audio, running AI inference, and returning generated speech.

Base URL

```
http://localhost:8000
```

---

# Authentication

Authentication is currently not required.

Future versions will support:

- JWT Authentication
- Google OAuth
- API Keys

---

# Endpoints

---

## POST /api/clone

Generates cloned speech.

### Request

Content Type

```
multipart/form-data
```

Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| audio | File | Yes | Reference voice sample |
| text | String | Yes | Text to synthesize |

---

### Example Request

```bash
curl -X POST http://localhost:8000/api/clone \
-F "audio=@sample.wav" \
-F "text=Hello from EchoAI"
```

---

### Success Response

Status

```
200 OK
```

Response

```
Generated WAV File
```

Content-Type

```
audio/wav
```

---

### Error Responses

400

```json
{
  "detail": "Audio file missing"
}
```

---

400

```json
{
  "detail": "Text cannot be empty"
}
```

---

415

```json
{
    "detail":"Unsupported audio format"
}
```

---

500

```json
{
    "detail":"Voice generation failed"
}
```

---

## GET /health

Checks server health.

### Example

```bash
curl http://localhost:8000/health
```

Success Response

```json
{
  "status":"healthy"
}
```

---

# Processing Flow

Client

↓

Upload Audio

↓

Validate Request

↓

Audio Processing

↓

Model Loading

↓

Voice Generation

↓

Save Output

↓

Return WAV

---

# Supported Formats

Input

- WAV
- MP3
- FLAC
- OGG

Output

- WAV

---

# Performance

Typical flow

Request Received

↓

Validation

↓

Audio Preprocessing

↓

CUDA Inference

↓

WAV Generation

↓

Response

---

# Future Endpoints

```
POST /api/history

GET /api/history

DELETE /api/history/{id}

POST /api/auth/login

POST /api/auth/logout

GET /api/models

POST /api/models/select

POST /api/settings
```

---

# Rate Limiting

Planned

- 20 requests/minute
- JWT based
- User quotas

---

# Versioning

Current Version

```
v1
```

Future

```
v2
```

will introduce:

- Authentication
- Voice Library
- User History
- Streaming Responses

---

# API Documentation

When running locally, interactive documentation is available at

```
/docs
```

powered by FastAPI's OpenAPI integration.