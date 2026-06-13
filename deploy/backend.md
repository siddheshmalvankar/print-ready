# Backend Deployment

Recommended low-cost MVP targets:

- Google Cloud Run
- Fly.io
- Render
- Railway

Deployment steps:

1. Build `Dockerfile.backend`.
2. Set all variables from `backend/.env.example`.
3. Disable `ENABLE_FAKE_INTEGRATIONS`.
4. Attach Firebase service account as a secret.
5. Configure Razorpay webhook URL: `/api/v1/payments/razorpay/webhook`.
6. Enable Sentry.
7. Run smoke checks: `/health`, `/docs`, product listing, checkout create.

Rollback:

1. Keep the previous container revision.
2. Route traffic back to the previous revision.
3. Pause Razorpay webhook retries only if duplicate processing is detected.

