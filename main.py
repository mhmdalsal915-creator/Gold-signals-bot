
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET")

@app.route("/", methods=["GET"])
def home():
    return "Gold Signals Bot is running!"

@app.route("/signal", methods=["POST"])
def signal():
    data = request.get_json(silent=True) or {}

    if data.get("secret") != WEBHOOK_SECRET:
        return jsonify({"error": "Unauthorized"}), 401

    action = str(data.get("action", "")).upper()
    price = data.get("price")

    if action not in ["BUY", "SELL"] or price is None:
        return jsonify({"error": "Invalid signal"}), 400

    message = f"{action} XAUUSDm\nEntry Price: {price}"

    response = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": message},
        timeout=15
    )

    return jsonify({"sent": response.ok}), 200 if response.ok else 502
