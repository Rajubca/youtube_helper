# VidIQ Clone MVP

## Project Structure
- `backend/`: Django + DRF + Redis
- `frontend/`: Next.js
- `extension/`: Chrome Extension

## Setup Instructions

### Backend
1. `cd backend`
2. `pip install -r requirements.txt`
3. Configure `.env` (or use defaults in `settings.py` for dev).
4. `python3 manage.py migrate`
5. `python3 setup_social_app.py` (to create dummy Google App).
6. `python3 manage.py runserver`

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

### Extension
1. Load `extension/` directory as an "Unpacked Extension" in Chrome.
2. Visit YouTube.

## ⚠️ Important Extension Limitation (Mixed Content)
The extension attempts to fetch data from `http://localhost:8000` (HTTP) while you are browsing `https://www.youtube.com` (HTTPS).
Modern browsers block "Mixed Content" (insecure HTTP requests from secure HTTPS pages).

**To test the extension successfully:**
1.  **Option A (Recommended for Dev):** Use a tunneling service like **ngrok** to expose your local Django server over HTTPS.
    - `ngrok http 8000`
    - Update `extension/content.js` and `backend/config/settings.py` (CORS) with the new HTTPS URL.
2.  **Option B (Quick Test):** Allow insecure content for YouTube (Click the Lock icon in address bar -> Site Settings -> Insecure Content -> Allow). **Not recommended for security.**

## Notes
- Redis is configured. For production speed, ensure a real Redis instance is connected.
- Placeholder credentials are used for Google OAuth. Update `SocialApp` in Django Admin (`http://localhost:8000/admin`).
