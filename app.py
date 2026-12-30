
from flask import Flask, jsonify
import os

# Create the Flask application
app = Flask(__name__)

# Application configuration
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "development")


# Endpoint 1: Homepage
@app.route("/")
def home():
    return {
        "message": "Welcome to DevOps Deployment Monitor",
        "version": APP_VERSION
    }


# Endpoint 2: Health check
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Deployment Monitor"
    }), 200


# Endpoint 3: Users API
@app.route("/api/users")
def users():
    user_list = [
        {"id": 1, "name": "John"},
        {"id": 2, "name": "Alex"},
        {"id": 3, "name": "Sam"}
    ]

    return jsonify(user_list)


# Endpoint 4: Application status
@app.route("/api/status")
def status():
    return jsonify({
        "application": "DevOps Deployment Monitor",
        "version": APP_VERSION,
        "environment": APP_ENV,
        "status": "running"
    })

# Endpoint 5: Application information
@app.route("/api/info")
def info():
    return jsonify({
        "application": "DevOps Deployment Monitor",
        "version": APP_VERSION,
        "environment": APP_ENV
    })

# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
