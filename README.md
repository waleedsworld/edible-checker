# Edible Checker 🍎

A Flask web app that uses Groq's vision AI to determine if objects in images are edible.

## Features
- Upload images via drag-and-drop or file picker
- AI-powered analysis using Llama 4 Scout vision model
- Clean, modern UI with popup results
- Shows verdict (Yay/Nay) and detailed description

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set your Groq API key:
```bash
export GROQ_API_KEY=your_api_key_here
```

3. Run the app:
```bash
python app.py
```

4. Open http://localhost:5022 in your browser

## Live Demo
🌐 https://edible-checker.doless.work

## Tech Stack
- Flask 3.0.0
- Groq API (Llama 4 Scout)
- HTML/CSS/JavaScript
