import os
import platform
import sys
from flask import Flask, jsonify
import redis
import psycopg

app = Flask(__name__)

@app.get("/healthz")
def healthz():
    return {"ok": True}

@app.get("/info")
def info():
    return jsonify({
        "service": os.environ.get("SERVICE_NAME", "platform-api"),
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "uid": os.getuid(),
        "pid": os.getpid(),
    })

@app.get("/db")
def db_check():
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version()")
            return {"postgres": cur.fetchone()[0]}

@app.get("/cache")
def cache_check():
    r = redis.from_url(os.environ["REDIS_URL"])
    r.set("day3:ping", "pong", ex=60)
    return {"redis": r.get("day3:ping").decode()}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))