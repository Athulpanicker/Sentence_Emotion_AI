from transformers import pipeline


class EmotionEngine:

    def __init__(self):
        print("Loading Emotion Detection AI model...")

        self.model_name = "j-hartmann/emotion-english-distilroberta-base"

        self.emotion_classifier = pipeline(
            "text-classification",
            model=self.model_name
        )

        print("Emotion AI model loaded successfully!")

    def predict_emotion(self, sentence):

        if not sentence or not sentence.strip():
            raise ValueError("Please enter a sentence.")

        results = self.emotion_classifier(
            sentence,
            top_k=None
        )

        results = sorted(
            results,
            key=lambda item: item["score"],
            reverse=True
        )

        main_emotion = results[0]

        return {
            "emotion": main_emotion["label"].lower(),
            "confidence": round(main_emotion["score"] * 100, 2),
            "scores": {
                item["label"].lower(): round(item["score"] * 100, 2)
                for item in results
            }
        }