from flask import Flask, request
import os

app = Flask(__name__)

# Set your verify token directly (you can later use dotenv)
VERIFY_TOKEN = "my_verify_token_123"

@app.route("/", methods=["GET"])
def home():
    return "Server is running fine ✅", 200

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        mode = request.args.get("hub.mode")
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")

        print("👉 Received verification request:")
        print("mode:", mode, "token:", token, "challenge:", challenge)

        if mode == "subscribe" and token == VERIFY_TOKEN:
            print("✅ Webhook verified successfully!")
            return challenge, 200
        else:
            print("❌ Verification failed. Invalid token.")
            return "Verification token mismatch", 403

    if request.method == "POST":
        data = request.get_json()
        print("📩 Received POST data:", data)
        return "EVENT_RECEIVED", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
