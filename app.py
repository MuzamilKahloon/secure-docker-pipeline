from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "My first DevSecOps project"

@app.route("/health")
def health():
    return {"status": "ok"}
