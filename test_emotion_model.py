from transformers import pipeline

print("=" * 50)
print("SENTENCE EMOTION DETECTION AI")
print("=" * 50)

model_name = "j-hartmann/emotion-english-distilroberta-base"

print("\nLoading AI model...")
print("Please wait. This may take some time on the first run.")

emotion_model = pipeline(
    "text-classification",
    model=model_name,
    top_k=None
)

print("\nAI Model loaded successfully!")
print("You can now test sentences.\n")

while True:
    sentence = input("Enter a sentence (or type 'exit' to quit): ")

    if sentence.lower() == "exit":
        print("Program closed.")
        break

    if not sentence.strip():
        print("Please enter a valid sentence.")
        continue

    results = emotion_model(sentence)[0]

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    print("\n--- Emotion Prediction ---")
    print("Main Emotion :", results[0]["label"].upper())
    print("Confidence  :", round(results[0]["score"] * 100, 2), "%")

    print("\nAll Emotion Scores:")

    for result in results:
        print(
            result["label"].capitalize(),
            ":", 
            round(result["score"] * 100, 2),
            "%"
        )

    print("-" * 50)