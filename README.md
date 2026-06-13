# PrintReady India

A multilingual marketplace for customizable printable digital products.

PrintReady India is a deterministic template marketplace. Templates are curated as structured JSON layouts; AI is limited to text assistance such as spell correction, grammar correction, translation, content moderation, and text-fit suggestions.

## Apps

- `frontend`: React, TypeScript, Vite, Tailwind CSS, React Router, Zustand, React Hook Form, Zod, TanStack Query.
- `backend`: Python FastAPI, Firestore, Firebase Auth, Firebase Storage, Razorpay, Resend, ReportLab, Pillow.
- `firestore`: production-oriented security rules and indexes.
- `docs`: architecture, API, deployment, and launch readiness.

## Quick Start

```bash
cp .env.example .env
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

docker compose up --build
```

Frontend: http://localhost:5173

Backend API: http://localhost:8000/docs

## Core Principle

Do not build an AI-first design generator. Rendering is deterministic and JSON-driven. AI can help users improve text, but it must never generate layouts, change element placement, or create printable artwork.

