from flask import Flask, render_template, request, jsonify
from groq import Groq
import base64
import os

app = Flask(__name__)

# Initialize Groq client from environment variable
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # Get the uploaded image
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        image_file = request.files['image']
        
        # Encode image to base64
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')
        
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
            model="meta-llama/llama-4-scout-17b-16e-instruct",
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
