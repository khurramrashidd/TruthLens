import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import json, re

app = Flask(__name__)

# Hardcoded Gemini API key (⚠️ only for demo, not production)
genai.configure(api_key=os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY"))

# Use Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.form.get("text")
    if not text:
        return jsonify({"error": "No text provided"}), 400

    try:
        prompt = f"""
        Analyze the following text for misinformation, fraud, or fake content.
        Return JSON with fields:
        - credibility_score (0–100, higher = more trustworthy)
        - flagged_words (list)
        - explanation (short reasoning, max 3 sentences)

        Text: {text}
        """

        response = model.generate_content(prompt)
        output = response.text.strip()

        # Try parsing JSON
        json_str = re.search(r"\{.*\}", output, re.S)
        if json_str:
            result = json.loads(json_str.group(0))
        else:
            result = {
                "credibility_score": 50,
                "flagged_words": [],
                "explanation": output
            }

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
