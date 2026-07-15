<div align="center">

# Edible Checker 🍎

### Snap a photo, get a verdict — is it edible?

Point your camera at *anything* — a ripe mango, a mystery mushroom, a rubber duck —
and a vision model comes back with a cheerful **Yay! 🎉** or a firm **Nay! ❌**,
plus a plain-English reason why.

<br />

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Groq](https://img.shields.io/badge/Groq-Llama%204%20Scout-F55036?logo=meta&logoColor=white)](https://groq.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
[![Build step](https://img.shields.io/badge/build%20step-none-14b8a6.svg)](#-tech-stack)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-8b5cf6.svg)](#-contributing)

<br />

![Edible Checker in action](assets/demo.gif)

<sub>Drag in a photo → the model looks → a verdict pops up. That's the whole loop.</sub>

</div>

---

> [!WARNING]
> **A pinch of common sense, please.** This is a fun demo, not a dietitian or a
> toxicologist. Never eat something just because an app said so. When in doubt,
> throw it out.

Edible Checker is a tiny, cheerful Flask app that puts a vision model to work as
your personal food-safety sidekick. It's fast, it's a little silly, and it fits
in a single afternoon of reading — no frameworks to wrestle, no build step, no
npm lockfile the size of a novel.

---

## ✨ Features

- **📸 Drag, drop, or click** — upload an image however you like.
- **🧠 AI vision verdict** — powered by Groq's Llama 4 Scout vision model.
- **🎉 Instant popup result** — a big verdict and a plain-English description.
- **📊 Confidence badge** — the model rates how sure it is (Low / Medium / High).
- **🕘 Recent scans** — your last few verdicts, kept locally in your browser.
- **📱 Mobile-friendly** — responsive layout that behaves down to phone width.
- **🌗 Dark mode** — respects your system's light/dark preference automatically.
- **⌨️ Keyboard & a11y friendly** — tab to the drop zone, hit Enter, `Esc` closes the result.
- **🩺 `/health` endpoint** — a quick JSON liveness check for uptime monitors.
- **🛟 Graceful degradation** — no API key? The page still loads and tells you why.
- **🚦 Guardrails** — rejects empty files and oversized uploads before calling the API.

---

## 🖼️ A look inside

| Home | Verdict popup | Mobile |
| :--: | :-----------: | :----: |
| ![Home screen](docs/media/hero.png) | ![Result modal](docs/media/result-modal.png) | ![Mobile view](docs/media/mobile.png) |

> The animated `assets/demo.gif` above is a lightweight placeholder — drop in a
> real screen recording of the drag → verdict flow to bring the top of the page
> to life.

---

## 🚀 Quick start (for absolute beginners)

You'll need **Python 3.9+** and a free **Groq API key**. That's the whole list.

### 1. Grab the code

```bash
git clone https://github.com/waleedsworld/edible-checker.git
cd edible-checker
```

### 2. Make a virtual environment

Keeps this project's packages tidy and separate from the rest of your system.

```bash
python3 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Get a Groq API key (free)

1. Head to <https://console.groq.com/keys>.
2. Sign in and create a new key.
3. Copy it somewhere safe for the next step.

### 5. Tell the app about your key

```bash
export GROQ_API_KEY=your_api_key_here     # Windows PowerShell: $env:GROQ_API_KEY="your_api_key_here"
```

Prefer a file? Copy `.env.example` to `.env`, paste your key in, and load it with
your favorite dotenv tool.

### 6. Run it!

```bash
python app.py
```

Now open **<http://localhost:5022>** and start checking. 🍽️

> No key handy? The app still boots — you'll just see a friendly banner telling
> you analysis is offline until a key is set.

---

## 🎮 Usage

1. Open the app and **drop an image** onto the drop zone (or click to browse).
2. Hit **Check** and wait a beat while the model looks.
3. Read the verdict — a celebratory or cautionary popup with a short explanation.
4. Press `Esc` or the reset control to clear and try another shot.

Prefer the command line? Every verdict is just a POST away:

```bash
# Ask the running server about a local image
curl -s -F "image=@lunch.jpg" http://localhost:5022/analyze | python3 -m json.tool
```

```jsonc
{
  "verdict": "Yay! 🎉",
  "description": "A ripe red apple — a common, safe-to-eat fruit.",
  "is_edible": true
}
```

Health check for your uptime monitor:

```bash
curl -s http://localhost:5022/health
# {"status": "ok", "model": "meta-llama/llama-4-scout-17b-16e-instruct", "ai_ready": true}
```

---

## ⚙️ Configuration

Everything is controlled by environment variables, all optional except the key:

| Variable          | Default                                       | What it does                              |
| ----------------- | --------------------------------------------- | ----------------------------------------- |
| `GROQ_API_KEY`    | *(none)*                                      | Your Groq key. Required for analysis.     |
| `PORT`            | `5022`                                        | Port the server listens on.               |
| `MODEL`           | `meta-llama/llama-4-scout-17b-16e-instruct`   | Vision model used for the verdict.        |
| `MAX_IMAGE_BYTES` | `8388608` (8 MB)                              | Largest upload accepted before rejection. |

---

## 🧭 Architecture

One small Flask file, one inline-everything template, one vision API. No database,
no queue, no build pipeline — the request is the whole story.

```mermaid
flowchart LR
    U([You]) -->|drop image| B[Browser UI<br/>index.html]
    B -->|POST /analyze| F[Flask app.py]
    F -->|guardrails:<br/>empty? too big?| F
    F -->|base64 image + prompt| G[(Groq<br/>Llama 4 Scout)]
    G -->|EDIBLE / DESCRIPTION| F
    F -->|verdict JSON| B
    B -->|🎉 or ❌ popup| U
```

**Request lifecycle**

1. You upload an image in the browser.
2. The frontend posts it to the `/analyze` route.
3. Flask checks the file (present, non-empty, under the size cap), then
   base64-encodes it and asks the Groq vision model whether it's edible.
4. The model replies in a tidy `EDIBLE / DESCRIPTION` format.
5. The server parses that into a verdict + description and returns JSON.
6. The page shows a celebratory (or cautionary) popup. 🎉

---

## 🗺️ Routes

| Method | Path       | Purpose                                             |
| ------ | ---------- | --------------------------------------------------- |
| `GET`  | `/`        | Serves the single-page UI.                          |
| `GET`  | `/health`  | Liveness probe: status, active model, `ai_ready`.   |
| `POST` | `/analyze` | Accepts an `image` file, returns the verdict JSON.  |

---

## 🧪 Tests

The app ships with a small [pytest](https://pytest.org) suite that covers the
reply parser and every HTTP route — no Groq key or network access required,
since the AI client is faked in the tests.

```bash
pip install -r requirements-dev.txt
pytest
```

You should see all tests pass in well under a second.

---

## 🛠️ Tech stack

- **Flask 3** — the whole backend in one small, readable file.
- **Groq API** — Llama 4 Scout for the vision smarts.
- **Vanilla HTML/CSS/JS** — no build tooling, no framework, no fuss.

---

## 📁 Project layout

```
edible-checker/
├── app.py               # Flask app: routes, image handling, Groq call
├── templates/
│   └── index.html       # The entire UI (styles + script inline)
├── tests/               # pytest suite (parser + route coverage)
├── assets/
│   └── demo.gif         # Demo animation for this README
├── docs/media/          # Screenshots for this README
├── requirements.txt     # Python dependencies
├── requirements-dev.txt # Test dependencies
└── .env.example         # Copy to .env and add your key
```

---

## 🌐 Live demo

Live demo — deploying soon.

---

## 🤝 Contributing

Issues and pull requests are welcome. Because there's no build step, the loop is
short: clone, set your key, `python app.py`, edit, refresh. Keep changes small and
readable — that's the spirit of the project.

---

## 📜 License

Released under the [MIT License](LICENSE) — do delightful things with it.
