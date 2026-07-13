# ☁️ EchoAI Deployment Guide

## Overview

This guide explains how to deploy EchoAI for development and production environments.

Current architecture:

Frontend → React + Vite

Backend → FastAPI

AI → Chatterbox TTS

GPU → NVIDIA CUDA

---

# Local Development

## Backend

Create a virtual environment

```bash
python -m venv .venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

Run

```bash
uvicorn app.main:app --reload
```

---

## Frontend

Install dependencies

```bash
npm install
```

Start

```bash
npm run dev
```

---

# Environment Variables

Backend

```env
HF_HOME=
MODEL_CACHE=
CUDA_VISIBLE_DEVICES=0
LOG_LEVEL=INFO
```

Frontend

```env
VITE_API_URL=http://localhost:8000
```

---

# Docker Deployment

Build

```bash
docker compose build
```

Run

```bash
docker compose up
```

---

# Frontend Deployment

Recommended

- Vercel

Build Command

```bash
npm run build
```

Output

```
dist/
```

---

# Backend Deployment

Development

Local GPU

Production

Recommended:

- GPU VM
- RunPod
- Azure GPU
- AWS EC2 GPU

---

# Production Checklist

- HTTPS enabled

- Environment variables configured

- Logging enabled

- Health endpoint available

- GPU available

- Model cache configured

- Error handling enabled

- Static assets optimized

---

# Health Check

```
GET /health
```

Expected

```json
{
  "status":"healthy"
}
```

---

# Monitoring

Recommended

- Better Stack

- Grafana

- Prometheus

---

# Scaling

Future deployment strategy

```
Load Balancer

↓

FastAPI

↓

Worker Pool

↓

GPU Nodes

↓

Storage
```

---

# Release Workflow

Development

↓

Testing

↓

Docker

↓

Deployment

↓

Monitoring

↓

Production