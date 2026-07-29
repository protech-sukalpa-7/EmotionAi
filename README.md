# EmotionAI — Facial Emotion Detection System

EmotionAI is a modern AI-powered facial emotion detection web application built using Flask, TensorFlow, Keras and OpenCV.

The application detects human emotions from:

* Uploaded images
* Real-time webcam streams

using a Convolutional Neural Network (CNN) trained for facial expression recognition.

---
🌐 Live Demo
🔗 https://huggingface.co/spaces/protech-sukalpa-7/EmotionAi
---

# Features

* Real-time webcam emotion detection
* Image upload emotion prediction
* Modern responsive frontend UI
* Flask backend architecture
* TensorFlow + Keras deep learning model
* OpenCV face detection
* Live streaming support
* AI dashboard style interface
* Professional dark themed design

---

# Supported Emotions

* Angry
* Disgust
* Fear
* Happy
* Neutral
* Sad
* Surprise

---

# Tech Stack

## Frontend

* HTML5
* CSS3
* JavaScript

## Backend

* Flask

## AI / Machine Learning

* TensorFlow
* Keras
* OpenCV
* NumPy

---

# Project Structure

```bash
EmotionAI/
│
├── app.py
├── requirements.txt
├── facialemotionmodel.json
├── facialemotionmodel.h5
├── haarcascade_frontalface_default.xml
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   ├── script.js
│   └── uploads/
│
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/emotionai.git
cd emotionai
```

---

# Create Virtual Environment

## Windows

```bash
python -m venv venv
venv\\Scripts\\activate
```

## Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Application

```bash
python app.py
```

Open browser:



---

# Model Information

The model:

* converts detected faces into grayscale
* resizes images to 48×48 pixels
* normalizes pixel values
* predicts emotion classes using CNN architecture

---

# Future Improvements

* User authentication
* Emotion analytics dashboard
* Emotion history storage
* REST API support
* Multiple face tracking
* Voice emotion recognition
* Docker deployment
* React frontend integration

---

# Screenshots

Add screenshots of:

* Homepage
* Upload prediction
* Live webcam detection

---

# Author

## Sukalpa Manna

AI & Computer Vision Developer

---

# License

This project is licensed under the MIT License.

---

# Acknowledgements

* TensorFlow
* OpenCV
* Flask
* Keras
* Deep Learning Community
