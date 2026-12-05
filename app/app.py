"""Sample Flask web service for CI/CD pipeline deployment."""

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    """Return service status message."""
    return jsonify({"status": "ok", "service": "cicd-final-project"})


@app.route("/health")
def health():
    """Return health check status."""
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)