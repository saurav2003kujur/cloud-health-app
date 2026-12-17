"""Tiny web app for Project 01: Cloud Architecture Map & First Live Deployment."""
import os
from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)

# Env vars: settings that live OUTSIDE your code (so secrets never go to GitHub).
APP_NAME = os.environ.get("APP_NAME", "My First Cloud App")
DATABASE_URL = os.environ.get("DATABASE_URL")  # optional, set on Render if you add a DB


@app.route("/")
def home():
    return jsonify(message=f"Hello from {APP_NAME}!", try_this="/health")


@app.route("/health")
def health():
    # Monitoring tools / Render call this URL to ask: "are you alive?"
    return jsonify(
        status="healthy",
        app=APP_NAME,
        database_configured=bool(DATABASE_URL),
        time=datetime.now(timezone.utc).isoformat(),
    ), 200


if __name__ == "__main__":
    # The cloud tells us which PORT to use through an env var; default 5000 locally.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
