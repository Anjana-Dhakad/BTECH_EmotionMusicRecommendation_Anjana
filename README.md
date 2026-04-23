# 🎵 Emotion-Based Music Recommendation System (MoodWave)

## 📌 Project Description
This project is an AI-based Emotion-Based Music Recommendation System that detects user emotions using multiple input methods such as text, voice, and facial expressions. Based on the detected emotion, the system recommends suitable music using YouTube.

---

## 🚀 Features
- 📝 Text-based emotion detection
- 🎤 Voice-based emotion detection
- 🎥 Facial emotion detection using webcam
- 🌍 Language-based music recommendation (Hindi, English, Marathi, Punjabi, Gujarati)
- 🎬 In-app YouTube music player
- 💎 Attractive UI using Streamlit

---

## 🧠 Technologies Used
- Python
- Streamlit
- OpenCV
- FER (Facial Emotion Recognition)
- TextBlob (NLP)
- SpeechRecognition

---

## ⚙️ How It Works
1. User selects input method (Text / Voice / Webcam)
2. Emotion is detected:
   - Text → Sentiment Analysis
   - Voice → Speech to Text → Sentiment Analysis
   - Webcam → Facial Emotion Recognition
3. Emotion is mapped to music category
4. Music is played using YouTube embedded player

---

## 📁 Project Structure
emotion_music_project/
│
├── app.py
├── music_data.py
├── requirements.txt
└── README.md


---

## ▶️ How to Run
1. Install dependencies:
pip install -r requirements.txt


2. Run the app:
streamlit run app.py


---

## ⚠️ Limitations
- Emotion detection accuracy may vary
- Voice input requires internet
- Facial detection depends on lighting conditions

---

## 🚀 Future Enhancements
- Spotify API integration
- User login & history tracking
- Deep learning custom model
- Playlist recommendation

---

## 👩‍💻 Author
Anjana Dhakad