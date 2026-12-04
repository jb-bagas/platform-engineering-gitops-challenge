import os
import platform
import sys
from flask import Flask, jsonify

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

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))