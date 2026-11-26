
const emotionEmojis = {
    joy: "😊",
    sadness: "😢",
    anger: "😡",
    fear: "😨",
    surprise: "😲",
    disgust: "🤢",
    neutral: "😐"
};

const sentenceInput = document.getElementById("sentence");
const analyzeBtn = document.getElementById("analyzeBtn");

sentenceInput.addEventListener("input", function () {
    document.getElementById("charCount").textContent =
        `${this.value.length} / 2000 characters`;
});

async function analyzeEmotion() {

    const sentence = sentenceInput.value.trim();

    const errorMessage = document.getElementById("errorMessage");
    const resultSection = document.getElementById("resultSection");

    errorMessage.textContent = "";
    resultSection.classList.add("hidden");

    if (!sentence) {
        errorMessage.textContent = "Please enter a sentence first.";
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing...";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                sentence: sentence
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to analyze sentence.");
        }

        displayResult(result);

    } catch (error) {

        errorMessage.textContent = error.message;

    } finally {

        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Analyze Emotion";

    }
}

function displayResult(result) {

    const emotion = result.emotion.toLowerCase();

    document.getElementById("emotionEmoji").textContent =
        emotionEmojis[emotion] || "🤔";

    document.getElementById("emotionName").textContent =
        emotion.toUpperCase();

    document.getElementById("confidence").textContent =
        `Confidence: ${result.confidence}%`;

    const scoresContainer =
        document.getElementById("scoresContainer");

    scoresContainer.innerHTML = "";

    for (const [name, score] of Object.entries(result.scores)) {

        const item = document.createElement("div");
        item.className = "score-item";

        const label = document.createElement("div");
        label.className = "score-label";

        const emotionName = document.createElement("span");
        emotionName.textContent =
            name.charAt(0).toUpperCase() + name.slice(1);

        const percentage = document.createElement("span");
        percentage.textContent = `${score}%`;

        label.append(emotionName, percentage);

        const progress = document.createElement("div");
        progress.className = "progress";

        const bar = document.createElement("div");
        bar.className = "progress-bar";

        bar.style.width = `${Math.max(0, Math.min(100, score))}%`;

        progress.appendChild(bar);

        item.append(label, progress);
        scoresContainer.appendChild(item);
    }

    document.getElementById("resultSection").classList.remove("hidden");
}
