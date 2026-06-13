# Cloudflare Pages Deployment

Build settings:

- Root directory: `frontend`
- Build command: `npm ci && npm run build`
- Output directory: `dist`

Environment variables:

- `VITE_API_BASE_URL`
- `VITE_FIREBASE_API_KEY`
- `VITE_FIREBASE_AUTH_DOMAIN`
- `VITE_FIREBASE_PROJECT_ID`
- `VITE_RAZORPAY_KEY_ID`
- `VITE_GA_MEASUREMENT_ID`
- `VITE_CLARITY_PROJECT_ID`

Rollback:

1. Open Cloudflare Pages deployment history.
2. Select the last known good deployment.
3. Click rollback.
4. Verify home, product details, checkout, and order lookup.

