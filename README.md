

✅ `README.md` — Smart\_Home\_AI\_Project


 🏠 Smart Home AI Project

An AI-powered Smart Home Management System that integrates **voice recognition**, **facial emotion detection**, and **gas level monitoring** to create a safer and smarter living environment.

---

 🚀 Features

- 🎤 Voice Command Listener
  Control home automation using natural voice commands.

- 😐 Emotion Detection 
  Detect user emotion through facial expressions using webcam and deep learning.

- ⚠️ Gas Level Monitoring 
  Simulate or monitor gas levels and raise alerts when dangerous levels are detected.


 🧠 Technologies Used
- `Python 3.x`
- `TensorFlow` & `Keras`
- `DeepFace`
- `OpenCV`
- `SpeechRecognition`
- `PyAudio`
- `Random`, `time`, `os`, `threading`

---

 📁 Project Structure

```

Smart\_Home\_AI\_Project/
├── dashboard/
│   ├── main.py                   # Runs all components together
│   ├── emotion\_detector.py       # Facial expression detection
│   ├── voice\_command.py          # Voice command handler
│   ├── gas\_simulator.py          # Gas level simulation
├── README.md
├── requirements.txt
└── .gitignore

 ⚙️ How to Run

1. Clone the repo**

```bash
git clone https://github.com/yourusername/Smart_Home_AI_Project.git
cd Smart_Home_AI_Project
````

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the project

```bash
cd dashboard
python main.py
```

---

📦 Requirements

```
tensorflow
opencv-python
deepface
speechrecognition
pyaudio
```

If `pyaudio` fails to install:

```bash
pip install pipwin
pipwin install pyaudio
```

---

 📸 Emotion Detection Info

* Uses `DeepFace` with pre-trained weights
* Automatically downloads facial expression model on first run

---

 🧪 Sample Outputs

```bash
Gas Level: 849 ppm
⚠️ ALERT: Dangerous Gas Level Detected!

🎤 Listening for command...
📸 Webcam started. Press 'q' to quit.
Emotion Detected: Happy
```

---

👩‍💻 Author

Polisetty Lahari
AI & ML Enthusiast 
---
📜 License

This project is for educational and academic purposes.

