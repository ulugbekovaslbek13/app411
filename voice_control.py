# Ishga tushirishdan oldin: pip install SpeechRecognition pyaudio
import speech_recognition as sr
import os

r = sr.Recognizer()
print("🤖 Ovozli buyruq tizimi yoqildi (Mikrofonga gapiring)...")

with sr.Microphone() as source:
    audio = r.listen(source)
    try:
        text = r.recognize_google(audio, language="en-US").lower()
        print(f"Eshitilgan buyruq: {text}")
        if "shutdown" in text:
            print("🛑 Kompyuter o'chirilmoqda...")
            os.system("shutdown /s /t 1")
        elif "restart" in text:
            print("🔄 Kompyuter qayta yuklanmoqda...")
            os.system("shutdown /r /t 1")
    except Exception:
        print("❌ Buyruq tushunarsiz yoki mikrofon ishlamadi.")