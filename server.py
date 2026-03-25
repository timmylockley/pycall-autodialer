from flask import Flask, request, jsonify
from twilio.rest import Client
import pandas as pd
import threading
from security import encrypt, decrypt

app = Flask(__name__)

TWILIO_SID = None
TWILIO_TOKEN = None
TWILIO_FROM = None

contacts = []
current_index = 0
is_running = False
delay = 3


# ================= SETTINGS =================
@app.route("/api/settings", methods=["POST"])
def save_settings():
    global TWILIO_SID, TWILIO_TOKEN, TWILIO_FROM

    data = request.json
    TWILIO_SID = encrypt(data["sid"])
    TWILIO_TOKEN = encrypt(data["token"])
    TWILIO_FROM = data["from"]

    return jsonify({"status": "saved"})


# ================= UPLOAD =================
@app.route("/api/upload", methods=["POST"])
def upload():
    global contacts

    file = request.files["file"]

    if file.filename.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    contacts = []

    for i, row in df.iterrows():
        contacts.append({
            "id": i,
            "name": str(row.get("name", "Unknown")),
            "phone": str(row.get("phone")),
        })

    return jsonify({"count": len(contacts)})


# ================= DIAL FUNCTION =================
def dial(phone):
    client = Client(
        decrypt(TWILIO_SID),
        decrypt(TWILIO_TOKEN)
    )

    call = client.calls.create(
        to=phone,
        from_=TWILIO_FROM,
        twiml='<Response><Pause length="60"/>',
        status_callback="http://YOUR_PUBLIC_URL/status",
        status_callback_event=["completed"]
    )

    print("📞 Calling:", phone)
    return call.sid


# ================= START CAMPAIGN =================
@app.route("/api/start", methods=["POST"])
def start():
    global current_index, is_running

    if not contacts:
        return jsonify({"error": "No contacts uploaded"}), 400

    current_index = 0
    is_running = True

    dial(contacts[0]["phone"])

    return jsonify({"status": "started"})


# ================= STATUS WEBHOOK =================
@app.route("/status", methods=["POST"])
def status():
    global current_index, is_running

    call_status = request.form.get("CallStatus")

    if call_status in ["completed", "no-answer", "busy", "failed"] and is_running:
        current_index += 1

        if current_index < len(contacts):
            next_phone = contacts[current_index]["phone"]

            threading.Timer(delay, lambda: dial(next_phone)).start()
        else:
            print("✅ Campaign finished")
            is_running = False

    return ("", 200)


# ================= STOP =================
@app.route("/api/stop", methods=["POST"])
def stop():
    global is_running
    is_running = False
    return jsonify({"status": "stopped"})


if __name__ == "__main__":
    app.run(port=5000, debug=True)
