from emotion_engine import EmotionEngine

# Create the emotion AI engine
engine = EmotionEngine()

print("\nSentence Emotion Detection")
print("=" * 40)

while True:

    sentence = input("\nEnter a sentence (or type 'exit'): ")

    if sentence.lower().strip() == "exit":
        print("Program closed.")
        break

    try:

        result = engine.predict_emotion(sentence)

        print("\nPredicted Emotion:", result["emotion"].upper())
        print("Confidence:", result["confidence"], "%")

        print("\nAll Emotion Scores:")

        for emotion, score in result["scores"].items():
            print(f"{emotion.capitalize():10} : {score}%")

    except ValueError as error:
        print("Error:", error)

    except Exception as error:
        print("Something went wrong:", error)