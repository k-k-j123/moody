# Moody

## Google OAuth setup

Create a Google OAuth 2.0 Web application client. Set `GOOGLE_REDIRECT_URI` in
`.env` to your app's public callback URL, then add that exact same URL to the
client's authorized redirect URIs in Google Cloud Console. For local development:

```text
http://localhost:8000/auth/google/callback
```

Copy `.env.example` to `.env` and replace the placeholders:

```bash
cp .env.example .env
```

Generate a stable `SESSION_SECRET` (for example, with
`python -c "import secrets; print(secrets.token_urlsafe(32))"`) and keep it the
same across workers and restarts. The app refuses to start without it.

When signing in locally, use the same hostname throughout the flow. If
`GOOGLE_REDIRECT_URI` uses `localhost`, start sign-in from `localhost`, not
`127.0.0.1`.

Run the app with:

```bash
uv run uvicorn moody.main:app --app-dir src --reload
```

Visit `/` for the landing page. Its **Use now** button opens the journal at
`/home`, which redirects to Google sign-in when needed. Successful sign-in
creates the local user on first login and opens the journal. Authenticated API
routes use the same session; the journal's **Log out** button ends it.