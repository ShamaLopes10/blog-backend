import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = Flask(__name__)
CORS(app, origins=["https://your-frontend-domain.com"])

@app.post("/generate")
def generate_blog():
    data = request.json
    prompt = data.get("prompt", "")

    full_prompt = f"Write a polished, well-formatted 1000-word blog on: {prompt}"

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",     # FREE, powerful
            messages=[
                {"role": "user", "content": full_prompt}
            ],
            max_tokens=1200,
            temperature=0.7,
        )

        blog_text = completion.choices[0].message.content

        return jsonify({"blog": blog_text})

    except Exception as e:
        return jsonify({"blog": f"Error: {str(e)}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
