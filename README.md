# Edible Checker 🍎

**Snap a photo, get a verdict: is it edible?**

Edible Checker is a tiny, cheerful Flask app that puts a vision model to work as
your personal food-safety sidekick. Drop in a picture of *anything* — a mango, a
mystery mushroom, a rubber duck — and it comes back with a friendly **Yay! 🎉**
or **Nay! ❌**, plus a short explanation of what it's looking at and why.

It's fast, it's a little silly, and it fits in a single afternoon of reading.
No frameworks to wrestle, no build step, no npm lockfile the size of a novel.

> ⚠️ **A pinch of common sense, please.** This is a fun demo, not a dietitian or
> a toxicologist. Never eat something just because an app said so. When in
> doubt, throw it out.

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

## ⚙️ Configuration

Everything is controlled by environment variables, all optional except the key:

| Variable          | Default                                       | What it does                              |
| ----------------- | --------------------------------------------- | ----------------------------------------- |
| `GROQ_API_KEY`    | *(none)*                                      | Your Groq key. Required for analysis.     |
| `PORT`            | `5022`                                        | Port the server listens on.               |
| `MODEL`           | `meta-llama/llama-4-scout-17b-16e-instruct`   | Vision model used for the verdict.        |
| `MAX_IMAGE_BYTES` | `8388608` (8 MB)                              | Largest upload accepted before rejection. |

---

## 🧭 How it works

1. You upload an image in the browser.
2. The frontend posts it to the `/analyze` route.
3. Flask base64-encodes the image and asks the Groq vision model whether it's edible.
4. The model replies in a tidy `EDIBLE / DESCRIPTION` format.
5. The server parses that into a verdict + description and sends it back as JSON.
6. The page shows a celebratory (or cautionary) popup. 🎉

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

## 🌐 Live demo

Live demo — deploying soon.

---

## 📁 Project layout

```
edible-checker/
├── app.py               # Flask app: routes, image handling, Groq call
├── templates/
│   └── index.html       # The entire UI (styles + script inline)
├── tests/               # pytest suite (parser + route coverage)
├── requirements.txt     # Python dependencies
├── requirements-dev.txt # Test dependencies
├── .env.example         # Copy to .env and add your key
└── docs/media/          # Screenshots for this README
```

---

## 📜 License

Released under the MIT License — do delightful things with it.
