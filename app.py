import streamlit as st
import cv2
from fer import FER
from textblob import TextBlob
from music_data import music
import webbrowser
import time
import speech_recognition as sr

# PAGE CONFIG
st.set_page_config(page_title="MoodWave 🎵", layout="wide")

# Initialize detector
detector = FER()

# SESSION STATE (for card click)
if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = None

# ---------------- PREMIUM CSS ----------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
}

/* Navbar */
.navbar {
    display: flex;
    justify-content: space-between;
    padding: 15px 30px;
    border-radius: 15px;
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(10px);
    margin-bottom: 20px;
}

.logo {
    font-size: 24px;
    font-weight: bold;
    color: #00ffcc;
}

/* Hero */
.hero {
    text-align: center;
    margin-top: 40px;
}

.hero h1 {
    font-size: 60px;
    color: white;
}

.glow {
    color: #00ffcc;
    text-shadow: 0 0 20px #00ffcc;
}

/* MAIN CARD */
.card {
    background: rgba(255,255,255,0.08);
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(15px);
    margin-top: 40px;
}

/* OPTION CARDS */
.option-card {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    transition: 0.3s;
    cursor: pointer;
}

.option-card:hover {
    transform: scale(1.05);
    box-shadow: 0 0 20px #00ffcc;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(90deg, #00ffcc, #00ccff);
    color: black;
    border-radius: 12px;
    height: 3em;
    font-weight: bold;
}

.center {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- NAVBAR ----------------
st.markdown("""
<div class="navbar">
    <div class="logo">MoodWave 🎵</div>
    <div style="color:white;">AI Music • Mood Powered</div>
</div>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
    <h1>Music that <span class="glow">feels</span> like you do</h1>
    <p style="color:lightgray;">Tell us your mood. We'll find your vibe 🎧</p>
</div>
""", unsafe_allow_html=True)

# ---------------- MAIN CARD ----------------
st.markdown('<div class="card">', unsafe_allow_html=True)

# LANGUAGE SELECT (always visible)
language = st.selectbox(
    "Language 🎶",
    ["Hindi", "English", "Marathi", "Punjabi", "Gujarati"]
)

# ---------------- MODE CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📝 Text"):
        st.session_state.selected_mode = "Text Input"

with col2:
    if st.button("🎥 Webcam"):
        st.session_state.selected_mode = "Webcam"

with col3:
    if st.button("🎤 Voice"):
        st.session_state.selected_mode = "Voice Input"

emoji_map = {
    "happy": "😄",
    "sad": "😢",
    "angry": "😡",
    "neutral": "😐",
    "surprise": "😲",
    "fear": "😨"
}

mode = st.session_state.selected_mode

# ---------------- TEXT ----------------
if mode == "Text Input":
    st.subheader("📝 Enter your mood")

    text = st.text_area("How are you feeling?")

    if st.button("✨ Detect & Play"):
        if text.strip() == "":
            st.warning("Enter something!")
        else:
            polarity = TextBlob(text).sentiment.polarity
            emotion = "happy" if polarity > 0 else "sad" if polarity < 0 else "neutral"

            emoji = emoji_map.get(emotion, "🎵")

            st.markdown(f"<h2 class='center'>{emoji} {emotion.upper()}</h2>", unsafe_allow_html=True)

            query = music[emotion][language][0]
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

# ---------------- VOICE ----------------
elif mode == "Voice Input":
    st.subheader("🎤 Speak your mood")

    if st.button("🎤 Speak Now"):
        try:
            recognizer = sr.Recognizer()

            with sr.Microphone() as source:
                st.info("Listening...")
                audio = recognizer.listen(source, timeout=5)

            text = recognizer.recognize_google(audio)
            st.success(f"You said: {text}")

            polarity = TextBlob(text).sentiment.polarity
            emotion = "happy" if polarity > 0 else "sad" if polarity < 0 else "neutral"

            emoji = emoji_map.get(emotion, "🎵")

            st.markdown(f"<h2 class='center'>{emoji} {emotion.upper()}</h2>", unsafe_allow_html=True)

            query = music[emotion][language][0]
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

        except:
            st.error("Mic not working")

# ---------------- WEBCAM ----------------
elif mode == "Webcam":
    st.subheader("🎥 Face Detection")

    if st.button("🎥 Start Camera"):
        cap = cv2.VideoCapture(0)
        st.info("Look at camera for 5 sec")

        emotion_counts = {}
        start_time = time.time()

        while True:
            ret, frame = cap.read()
            if not ret:
                st.error("Camera error")
                break

            result = detector.detect_emotions(frame)

            if result:
                emotions = result[0]["emotions"]
                current_emotion = max(emotions, key=emotions.get)
                emotion_counts[current_emotion] = emotion_counts.get(current_emotion, 0) + 1

                cv2.putText(frame, current_emotion, (20, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

            cv2.imshow("Mood Detection", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

            if time.time() - start_time > 5:
                break

        cap.release()
        cv2.destroyAllWindows()

        if emotion_counts:
            final_emotion = max(emotion_counts, key=emotion_counts.get)
            emoji = emoji_map.get(final_emotion, "🎵")

            st.markdown(f"<h2 class='center'>{emoji} {final_emotion.upper()}</h2>", unsafe_allow_html=True)

            query = music.get(final_emotion, {}).get(language, ["lofi music"])[0]
            webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        else:
            st.error("Face not detected")

st.markdown('</div>', unsafe_allow_html=True)