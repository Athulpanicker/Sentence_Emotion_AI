from flask import Flask, render_template, request, jsonify
from emotion_engine import EmotionEngine

app = Flask(__name__)

# Load AI model once when the application starts
engine = EmotionEngine()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Invalid request."}), 400

        sentence = data.get("sentence", "")

        if not sentence.strip():
            return jsonify({"error": "Please enter a sentence."}), 400

        result = engine.predict_emotion(sentence)

        return jsonify(result)

    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    except Exception:
        app.logger.exception("Emotion prediction failed")
        return jsonify({
            "error": "Unable to analyze the sentence. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)