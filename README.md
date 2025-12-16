                                                                                                    # Sign-Language-translator

# ✋ Sign Language Translator (Real-Time ASL Recognition)

A real-time Sign Language Translator that converts ASL hand gestures into text using a deep learning model, MediaPipe hand tracking and a React + Flask WebSocket pipeline. This was originally a team project, and this repository contains my enhanced backend + model version. The frontend was developed by the team.

## 🚀 Features
- Real-time gesture recognition
- MediaPipe hand detection & automatic hand region cropping
- MobileNetV2 model with transfer learning
- React frontend (team built) for real-time UI display
- Flask + Socket.IO real-time backend prediction
- Text-to-Speech (English and Hindi translation support)
- Supports A-Z + space + delete + nothing

## 🧠 Tech Stack
- **Frontend:** React.js, Socket.io Client (Team developed)
- **Backend:** Flask, Flask-SocketIO, CORS
- **Model:** TensorFlow / Keras (MobileNetV2)
- **Hand Detection:** MediaPipe Hands, OpenCV
- **TTS & Translation:** pyttsx3, GoogleTranslator

## 📂 Project Structure
```
sign-language-translator/
│── backend/
│   └── app.py
│── ml_model/
│   ├── model.py
│   └── trained_model/
│── frontend/   # team UI code
│── README.md
│── .gitignore
```

## 🧪 Model Training
```bash
python ml_model/model.py
```

## 🏃 Run Locally

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend
```bash
cd frontend
npm install
npm start
```

## 🧑‍💻 My Contribution
- MobileNetV2 model building and training
- MediaPipe hand ROI extraction and preprocessing
- Backend real-time prediction pipeline (Flask + WebSocket)
- Integrated TTS + Hindi translation
- Project restructuring & documentation
- GitHub repository management

*(Frontend interface was developed by the team.)*

## 🔮 Future Improvements
- Sentence formation and continuous gesture detection
- Support for ISL / BSL gesture models
- Complete deployment (Vercel + Render)
- Mobile application version

- ## Note on Project Evolution

This repository contains an earlier prototype built using
TensorFlow and a MobileNet-based hybrid architecture.

A more advanced PyTorch-based multimodal version with
confusion-aware curriculum learning is currently under development.


## ⭐ Support
If you find this project useful, please consider giving it a ⭐ star.

## 📜 License
MIT License
