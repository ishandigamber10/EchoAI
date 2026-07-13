# 🏗️ EchoAI Architecture

## Overview

EchoAI follows a layered architecture that separates presentation, API routing, business logic, AI inference, and file management into independent components. This modular approach improves maintainability, scalability, and testability while keeping AI-specific logic isolated from the web application.

---

# High-Level Architecture

```text
                   User
                     │
                     ▼
      React + TypeScript Frontend
                     │
          HTTP REST API Requests
                     │
                     ▼
             FastAPI Application
                     │
        ┌────────────┴────────────┐
        │                         │
   API Routers              Health Check
        │
        ▼
   Service Layer
        │
 ┌──────┼────────────┐
 │      │            │
 ▼      ▼            ▼
Audio  Metadata   Model Loader
Service Service
        │
        ▼
 Chatterbox TTS
        │
        ▼
 CUDA GPU
        │
        ▼
 Generated Audio
        │
        ▼
 HTTP Response (.wav)
```

---

# Architectural Principles

EchoAI is designed around the following engineering principles:

- Separation of Concerns
- Service-Oriented Backend
- Stateless REST API
- Modular React Components
- GPU-Accelerated AI Inference
- Reusable Utilities
- Production-Oriented Folder Structure

---

# Frontend Layer

Responsibilities:

- Audio Upload
- Text Input
- Recording Audio
- Playback
- API Communication
- Error Handling
- Responsive UI

Technologies

- React
- TypeScript
- TailwindCSS
- Framer Motion
- ShadCN UI

---

# API Layer

FastAPI exposes REST endpoints responsible for:

- Upload validation
- Audio preprocessing
- Voice cloning requests
- Health monitoring

The API layer contains minimal business logic and delegates processing to dedicated services.

---

# Service Layer

Business logic resides inside the service layer.

Responsibilities include:

- Audio processing
- Voice cloning
- Metadata handling
- Model initialization
- File management

This separation allows individual services to evolve independently.

---

# AI Inference Layer

EchoAI uses Chatterbox TTS for speech synthesis.

Pipeline

Reference Audio
↓

Feature Extraction
↓

Voice Embedding
↓

Text Processing
↓

Speech Synthesis
↓

Generated WAV

GPU acceleration is provided through NVIDIA CUDA using PyTorch.

---

# Storage Layer

EchoAI manages temporary assets through dedicated folders.

Uploads

Stores reference audio uploaded by users.

Outputs

Stores generated speech before returning it to the client.

Metadata

Stores generation metadata for future history features.

Logs

Application logging and debugging.

---

# Request Lifecycle

1. User uploads voice sample.
2. User enters text.
3. Frontend sends POST request.
4. FastAPI validates request.
5. Audio Service prepares audio.
6. Clone Service loads model.
7. Chatterbox generates speech.
8. Generated audio is stored.
9. Metadata is updated.
10. WAV file is returned.

---

# Error Handling

EchoAI provides centralized exception handling for:

- Missing audio
- Invalid formats
- Model loading failures
- GPU failures
- Internal server errors

---

# Scalability

Current architecture supports future additions including:

- Authentication
- Voice History
- User Accounts
- Cloud Storage
- Multiple AI Models
- Streaming Audio
- Queue-based Processing
- Background Workers

---

# Future Architecture

```text
Browser
    │
    ▼
React Frontend
    │
    ▼
API Gateway
    │
    ▼
FastAPI
    │
 ┌──┴────┐
 │       │
Queue   Workers
 │       │
 └──► Chatterbox
        │
        ▼
 Supabase Storage
```

---

# Design Goals

EchoAI prioritizes:

- Maintainability
- Readability
- Scalability
- Production Readiness
- Clean Architecture
- Modular Components