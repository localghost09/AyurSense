Deploying AyurSense on Render
=============================

Quick steps
1. Push this repository to GitHub (or connect your existing repo in Render).
2. In the Render dashboard, create a new Web Service.
   - Connect your Git provider and select the repo/branch.
   - Choose the Python environment (Render auto-detects from requirements.txt).
   - Build Command: leave blank (Render will run pip install -r requirements.txt).
   - Start Command: leave blank (Render will use the `Procfile`: `gunicorn -w 4 -b 0.0.0.0:$PORT app:app`).
3. Set environment variables in Render's dashboard:
   - `FLASK_ENV=production` (optional)
   - `SECRET_KEY` — set a strong secret (do NOT keep the one in `app.py`).

Notes & recommendations
- The Flask app entrypoint is `app.py` and exposes `app` (the WSGI callable). `Procfile` uses `app:app` which is `module:application`.
- I added `gunicorn` to `requirements.txt` and a `Procfile` so Render can start the service with a production WSGI server.
- Static files (in `static/`) are served by the Flask app; for higher performance, consider using a CDN or object storage.
- Replace `app.secret_key` in `app.py` with reading `SECRET_KEY` from the environment (I'll make that change if you want).
- If you need HTTPS or custom domains, configure them in the Render dashboard.

Optional improvements I can make now
- Read `SECRET_KEY` from environment in `app.py` and fall back to an error if missing.
- Add a minimal `render.yaml` for Infrastructure-as-Code deployment on Render.
- Add health check endpoint used by Render (e.g., `/health`) and recommend a health check URL.

If you'd like, I can make the `SECRET_KEY` env var change and add a `/health` endpoint now.

Detailed commands

- Generate a secure SECRET_KEY locally and copy it into Render's env var set:

```powershell
Set-Location -Path 'C:\Users\nikhi\OneDrive\Desktop\AyurSense\AyurSense'
.\.venv\Scripts\python.exe generate_secret.py
# copy the printed value into Render dashboard as SECRET_KEY
```

- Example GitHub + Render flow (once repo pushed):
   - In Render: "New Web Service" -> Connect GitHub -> choose repo/branch
   - Render will detect Python and use `requirements.txt` to install deps
   - Start command is taken from `render.yaml` / `Procfile`
   - Add runtime env var `SECRET_KEY` and set `FLASK_DEBUG=0`

Render YAML
- `render.yaml` is provided for convenience if you prefer IaC / `render` CLI usage. Review `name`, `region`, and `plan` before applying.
 
How to create a Render API key and find your Service ID
1. Create an API key in Render:
   - Log into Render (https://dashboard.render.com).
   - Click your avatar (top-right) -> Account Settings -> API Keys -> Create Key.
   - Copy the API key value (this will be your `RENDER_API_KEY`).

2. Find your Service ID:
   - Open the service you created (or create a new Web Service first).
   - In the service's "Overview" or "Settings" page locate the Service ID. It looks like a UUID.
   - Copy that value (this will be your `RENDER_SERVICE_ID`).

3. Add GitHub repository secrets (so CI can trigger deploys automatically):
   - Go to your GitHub repo -> Settings -> Secrets and variables -> Actions -> New repository secret.
   - Add `RENDER_API_KEY` and paste the key value.
   - Add `RENDER_SERVICE_ID` and paste the service id.

How to push and trigger the CI
1. Commit and push your changes (example):

```powershell
Set-Location -Path 'C:\Users\nikhi\OneDrive\Desktop\AyurSense\AyurSense'
git checkout -b add/render-deploy
git add .
git commit -m "Add Render deployment configuration and CI"
git push -u origin add/render-deploy
```

2. Open a Pull Request on GitHub and merge into `main` (or push directly to `main`). The GitHub Actions workflow will run and (if secrets are set) trigger a Render deploy.

If you'd like, I can craft a small PR summary and prepare the branch locally for you to push; tell me if you want that.


