# Emotion Detection Web App

A web application that predicts **human emotions from text input** using a fine-tuned **DistilBERT NLP model**. The application allows users to enter text and receive real-time emotion classification through an interactive web interface.

---

## Features

- Emotion classification from text input
- Fine-tuned **DistilBERT model** for NLP emotion detection
- Simple and interactive web interface
- Real-time predictions via backend API

---

## Tech Stack

### Machine Learning
- Python
- Hugging Face Transformers
- DistilBERT

### Backend
- Flask

### Frontend
- HTML
- CSS
- JavaScript

---

## Project Structure
emotion-web/
- model/ # Trained model files
- templates/ # HTML templates
- static/ # CSS / JS assets
- app.py # Flask backend server
- predict.py # Emotion prediction logic
- requirements.txt # Python dependencies

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/syedhammad-cs/nlp-emotion.git
cd emotion-web

python -m venv venv

venv\Scripts\activate

source venv/bin/activate

pip install -r requirements.txt

python app.py
```
---

## Usage

Open the web interface in your browser

Enter a sentence or text

The system predicts the emotion category

### Example emotions:

Joy

Sadness

Anger

Fear

Love

Surprise
 
---

## Future Improvements

1. Add emotion confidence scores

2. Improve UI with React

3. Deploy the model using cloud services

4. Support multilingual emotion detection

---

### Author
Syed Hammad Ali