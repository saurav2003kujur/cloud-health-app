# Cloud Health App – Project 01: Architecture Map & First Live Deployment

A tiny Flask web app deployed on Render with a `/health` endpoint.

**Live URL:** `https://YOUR-APP.onrender.com`  ← replace after deploying
**Health check:** `https://YOUR-APP.onrender.com/health` → `{"status": "healthy", ...}`

## Architecture Diagram

```mermaid
flowchart LR
    U[User / Browser] -->|1. types my-app.onrender.com| D[DNS]
    D -->|2. returns server IP| U
    U -->|3. HTTPS request, port 443| P[Reverse Proxy / Load Balancer<br/>TLS terminates here]
    P -->|4. forwards to app PORT| A[App Server<br/>Flask + Gunicorn]
    A -->|5. SQL query| DB[(Database<br/>PostgreSQL)]
    DB -->|6. rows| A
    A -->|7. JSON response| P
    P -->|8. HTTPS response| U
```

> The database box is the next step in the journey. Today the app runs without one;
> `/health` reports `database_configured` so you can see when `DATABASE_URL` is set.

## How a request travels (plain English)
1. You type the URL. 2. **DNS** turns the name into an IP address.
3. Your browser connects over **HTTPS** (encrypted). 4. The **reverse proxy** receives it
and passes it to the app on the right **port**. 5. The app reads its **env vars**,
talks to the database if needed, and 6. sends JSON back.

## Definitions
- **DNS (Domain Name System):** The internet's phonebook. It turns a name like `my-app.onrender.com` into the IP address of the server.
- **HTTPS:** HTTP with encryption (TLS). The padlock in the browser: nobody in the middle can read or change your data.
- **Port:** A numbered "door" on a server. One machine runs many programs; the port says which one should get the traffic (HTTP 80, HTTPS 443, our app often 5000/10000).
- **Env Vars (environment variables):** Settings kept outside your code, like `PORT` or `DATABASE_URL`. They keep secrets off GitHub and let the same code run locally and in the cloud.
- **Reverse Proxy:** A middleman in front of your app. It accepts public traffic, handles HTTPS, and forwards requests to the app server behind it (Render, Nginx and Cloudflare do this).

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
curl http://localhost:5000/health
```

## Deploy on Render
1. Push this repo to GitHub.
2. Render → New → Web Service → connect the repo.
3. Build: `pip install -r requirements.txt` · Start: `gunicorn app:app` · Health check path: `/health`
4. Deploy, then open `https://<your-app>.onrender.com/health`.

## Folder structure
```
cloud-health-app/
├── app.py
├── requirements.txt
├── render.yaml
├── .gitignore
└── README.md
```
