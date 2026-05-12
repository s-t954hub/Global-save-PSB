"""
Portfolio Backend Server - Ibeawuchi Samuel
Run: python app.py
Then open: http://localhost:5000
"""

from flask import Flask, request, jsonify, send_from_directory
import json
import os
from datetime import datetime

app = Flask(__name__, static_folder=".")


# ─── SERVE FRONTEND ────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Serve the main portfolio page."""
    return send_from_directory(".", "index.html")


# ─── CONTACT FORM ──────────────────────────────────────────────────────────────

MESSAGES_FILE = "messages.json"


def load_messages():
    """Load stored messages from JSON file."""
    if os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, "r") as f:
            return json.load(f)
    return []


def save_message(data: dict):
    """Append a new message to the JSON file."""
    messages = load_messages()
    messages.append(data)
    with open(MESSAGES_FILE, "w") as f:
        json.dump(messages, f, indent=2)


@app.route("/contact", methods=["POST"])
def contact():
    """Handle contact form submissions."""
    payload = request.get_json(silent=True)

    if not payload:
        return jsonify({"error": "Invalid JSON payload"}), 400

    name    = payload.get("name", "").strip()
    email   = payload.get("email", "").strip()
    message = payload.get("message", "").strip()

    # Basic validation
    if not name or not email or not message:
        return jsonify({"error": "All fields are required"}), 422

    entry = {
        "id":        len(load_messages()) + 1,
        "name":      name,
        "email":     email,
        "message":   message,
        "timestamp": datetime.now().isoformat(),
    }

    save_message(entry)

    print(f"\n📬 New message from {name} <{email}>")
    print(f"   {message[:80]}{'...' if len(message) > 80 else ''}")

    return jsonify({
        "success": True,
        "message": "Your message has been received! I'll get back to you soon.",
        "id":      entry["id"],
    }), 200


# ─── ADMIN: VIEW MESSAGES ──────────────────────────────────────────────────────

@app.route("/admin/messages", methods=["GET"])
def admin_messages():
    """
    Simple admin endpoint — view all contact messages.
    Access: GET http://localhost:5000/admin/messages
    (Protect this with auth in production!)
    """
    messages = load_messages()
    return jsonify({
        "total":    len(messages),
        "messages": messages,
    }), 200


# ─── HEALTH CHECK ──────────────────────────────────────────────────────────────

@app.route("/health")
def health():
    return jsonify({"status": "online", "owner": "Ibeawuchi Samuel"}), 200


# ─── RUN ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  🖥  Ibeawuchi Samuel — Portfolio Server")
    print("  📞  Contact: 07063150697")
    print("  🌐  http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)
