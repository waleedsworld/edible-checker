from flask import Flask, render_template, request, jsonify
from groq import Groq
import base64
import os

app = Flask(__name__)

# Model used for vision analysis. Override with the MODEL env var if you like.
MODEL = os.environ.get("MODEL", "meta-llama/llama-4-scout-17b-16e-instruct")

# Anything larger than this (in bytes) is rejected before we bother the API.
MAX_IMAGE_BYTES = int(os.environ.get("MAX_IMAGE_BYTES", 8 * 1024 * 1024))  # 8 MB

# Reject oversized request bodies during upload instead of buffering them fully
# in memory. A little headroom over MAX_IMAGE_BYTES covers multipart overhead.
app.config["MAX_CONTENT_LENGTH"] = MAX_IMAGE_BYTES + (1 * 1024 * 1024)

# Let the browser cache genuinely static assets for a while.
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7  # 7 days

# Initialize the Groq client lazily so the site still loads without a key.
_api_key = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=_api_key) if _api_key else None


@app.after_request
def set_cache_headers(response):
    """Sensible caching: never cache dynamic JSON, revalidate the HTML shell."""
    if response.mimetype == "application/json":
        response.headers.setdefault("Cache-Control", "no-store")
    elif response.mimetype == "text/html":
        # The page varies with server state (API key present or not), so keep it
        # fresh but allow conditional revalidation.
        response.headers.setdefault("Cache-Control", "no-cache")
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    return response


@app.route('/')
def index():
    return render_template('index.html', has_key=bool(_api_key))


@app.route('/health')
def health():
    """Tiny liveness probe: are we up, and is the AI wired in?"""
    return jsonify({'status': 'ok', 'model': MODEL, 'ai_ready': client is not None})


@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        if client is None:
            return jsonify({
                'error': 'GROQ_API_KEY is not set on the server. '
                         'Add it and restart to enable analysis.'
            }), 503

        # Get the uploaded image
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400

        image_file = request.files['image']
        image_bytes = image_file.read()

        if not image_bytes:
            return jsonify({'error': 'The uploaded file was empty.'}), 400

        if len(image_bytes) > MAX_IMAGE_BYTES:
            mb = MAX_IMAGE_BYTES / (1024 * 1024)
            return jsonify({'error': f'Image is too large (max {mb:.0f} MB).'}), 413

        # Encode image to base64
        base64_image = base64.b64encode(image_bytes).decode('utf-8')

        # Call Groq API
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Analyze this image and determine if the object shown is edible (safe for humans to eat). Respond in this exact format:\n\nEDIBLE: [Yes/No]\nDESCRIPTION: [Brief description of what you see and why it is or isn't edible]"
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}",
                            },
                        },
                    ],
                }
            ],
            model=MODEL,
        )

        response_text = chat_completion.choices[0].message.content

        # Parse response
        is_edible = "yes" in response_text.lower().split("description:")[0]
        verdict = "Yay! 🎉" if is_edible else "Nay! ❌"

        # Extract description
        if "DESCRIPTION:" in response_text:
            description = response_text.split("DESCRIPTION:")[1].strip()
        else:
            description = response_text

        return jsonify({
            'verdict': verdict,
            'description': description,
            'is_edible': is_edible
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5022))
    app.run(debug=False, host='0.0.0.0', port=port)
