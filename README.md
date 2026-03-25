# 📞 PyCall Auto Dialer

A secure, spreadsheet-powered auto-dialer that calls contacts **one-by-one automatically** using the Twilio Voice API.

Built with a simple frontend and a Python backend, this project is designed to be easy to run locally while still following **real-world security practices** (encrypted credentials, backend-only API calls).

---

# 🚀 Features

### 📄 Spreadsheet Input

* Upload `.csv` or `.xlsx` files
* Automatically parses contacts into the system

### 🔁 Sequential Auto Dialing

* Calls numbers **one after another**
* Waits until each call ends before moving to the next
* Configurable delay between calls

### 🔐 Secure by Design

* Twilio credentials are **encrypted (Fernet / AES)**
* No secrets exposed in frontend
* Backend-only API execution

### 📞 Real Calling

* Uses Twilio Voice API
* Supports:

  * Call initiation
  * Call completion tracking (via webhook)
  * Auto progression

---

# 🧱 Project Structure

```bash
pycall-autodialer/
│
├── backend/
│   ├── server.py          # Main Flask API
│   ├── security.py        # Encryption logic
│   ├── requirements.txt   # Python dependencies
│   └── secret.key         # Generated encryption key (auto)
│
├── frontend/
│   ├── index.html         # Simple UI
│   └── app.js             # API calls
│
└── README.md
```

---

# ⚙️ Installation & Setup

## 1. Clone the repository

```bash
git clone https://github.com/yourusername/pycall-autodialer.git
cd pycall-autodialer/backend
```

---

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Start the backend server

```bash
python server.py
```

Server will run at:

```
http://localhost:5000
```

---

## 4. Start the frontend

Open this file in your browser:

```
frontend/index.html
```

---

# 🔑 Twilio Setup

To use real calling, you need a Twilio account.

## Required:

* Account SID
* Auth Token
* Twilio phone number

### ⚠️ Trial accounts:

* Can only call **verified numbers**
* Limited capabilities

---

# 🌐 Webhook Setup (VERY IMPORTANT)

Twilio needs to notify your server when calls end.

## Use ngrok for local development:

```bash
ngrok http 5000
```

You’ll get a public URL like:

```
https://abc123.ngrok.io
```

---

## Update your backend:

In `server.py`, replace:

```python
status_callback="http://YOUR_PUBLIC_URL/status"
```

with:

```python
status_callback="https://abc123.ngrok.io/status"
```

---

# 📄 Spreadsheet Format

Your file must include:

```csv
name,phone
John Doe,+14155551234
Jane Smith,+13105559876
```

### Notes:

* Phone numbers must be in **E.164 format**
* Example: `+14155551234`

---

# ▶️ How It Works

1. Upload spreadsheet
2. Click **Start Auto Dial**
3. System will:

```text
Call first number
↓
Wait until call ends
↓
Wait X seconds (delay)
↓
Call next number
↓
Repeat until finished
```

---

# 🔐 Security Details

### Encryption

* Uses **Fernet (AES)** from `cryptography`
* Credentials stored encrypted in memory

### Why this matters:

* Prevents credential leaks
* Protects Twilio account from abuse

---

# ⚠️ Legal & Compliance

This software can place automated calls.

You are responsible for complying with:

* 🇺🇸 TCPA (Telephone Consumer Protection Act)
* 🇪🇺 GDPR
* 🇯🇵 Local telecom regulations (if applicable)
* Do Not Call (DNC) lists

### 🚫 Do NOT:

* Call random numbers
* Use without consent
* Spam recipients

### ✅ Only call:

* Opt-in users
* Verified leads

---

# 🧪 Development Notes

### Backend

* Flask API
* Handles:

  * File upload
  * Twilio calls
  * Webhook processing

### Frontend

* Lightweight HTML + JS
* Communicates via `fetch()`

---

# ⚡ Configuration Options

Inside `server.py`:

```python
delay = 3  # seconds between calls
```

You can adjust:

* Call delay
* Timeout (inside Twilio call)
* Retry logic (future upgrade)

---

# 🛑 Stop a Campaign

You can stop dialing anytime via:

```http
POST /api/stop
```

---

# 🧠 Limitations

* Single-threaded dialing (1 call at a time)
* No authentication (yet)
* No database (in-memory only)
* No UI dashboard (basic frontend)

---

# 🚀 Future Improvements

* 📊 Call analytics dashboard
* 👥 Multi-user authentication
* ☁️ Cloud deployment (AWS / GCP)
* 🤖 AI voice agent (text-to-speech + conversation)
* ⚡ Predictive dialing (multiple calls at once)
* 🎧 Call recordings & playback

---

# 🛠 Troubleshooting

### Calls not progressing?

* Check webhook URL (ngrok running?)
* Ensure `/status` endpoint is reachable

### Twilio errors?

* Verify SID / Token
* Check phone number format

### File not loading?

* Ensure correct CSV headers: `name,phone`

---

# 📜 License

MIT License

---

# 🤝 Contributing

Pull requests are welcome. For major changes:

* Open an issue first
* Describe your proposal

---

# 💡 Final Note

This project is a **foundation for a real auto-dialer system**.

With the right upgrades, it can evolve into:

* A full SaaS platform
* A call center tool
* An AI-powered outreach system

Use responsibly.
