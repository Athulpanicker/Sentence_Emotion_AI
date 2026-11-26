
# 🧠 Sentence Emotion Detection AI

A Python-based AI project that detects emotions from text sentences using a pretrained Natural Language Processing (NLP) model.

## 🚀 Project Overview

This project analyzes a sentence entered by the user and predicts its possible emotion.

It recognizes seven emotion categories:

- 😊 Joy
- 😢 Sadness
- 😡 Anger
- 😨 Fear
- 😲 Surprise
- 🤢 Disgust
- 😐 Neutral

The application displays the predicted emotion, confidence score, and scores for all seven emotion categories.

## 🛠️ Technologies Used

- Python
- Flask
- Hugging Face Transformers
- PyTorch
- HTML
- CSS
- JavaScript

## 🤖 AI Model

Model: j-hartmann/emotion-english-distilroberta-base

The project uses a pretrained DistilRoBERTa model for text emotion classification.

## 📂 Project Structure

```text
Sentence_Emotion_AI/
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── app.py
├── emotion_engine.py
├── test_engine.py
├── test_emotion_model.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Sentence_Emotion_AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Visit:

http://127.0.0.1:5000

The pretrained AI model will be downloaded automatically the first time it is loaded, so an internet connection is required.

## 🎯 Features

- Sentence-based emotion detection
- Seven emotion categories
- Emotion prediction with confidence score
- Individual emotion scores
- Simple and responsive web interface
- Pretrained AI model integration

## ⚠️ Disclaimer

Emotion predictions are estimates made by an AI model. They do not necessarily represent a person's actual feelings or mental state.

## 👨‍💻 Author

Athul RC



