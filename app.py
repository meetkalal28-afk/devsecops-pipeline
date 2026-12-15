from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>DevSecOps Pipeline - Meet Kalal</h1><p>Ye app security checks pass karke deploy hua hai.</p>"


@app.route("/health")
def health():
    return {"status": "ok"}
