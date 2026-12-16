import os

from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return {
        "application": "demo-app",
        "version": os.getenv("APP_VERSION", "local"),
    }


@app.get("/health")
def health():
    return {"status": "ok"}
