import speech_recognition as sr
import pyttsx3

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening for command...")
        speak("Please say your command.")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print(f"✅ Recognized: {command}")
        speak(f"You said {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand that.")
    except sr.RequestError:
        speak("Speech service unavailable.")
    return ""

if __name__ == "__main__":
    while True:
        command = listen_command()
        if "turn on light" in command:
            speak("Turning on the lights.")
        elif "emergency" in command:
            speak("Sending emergency alert!")
        elif "exit" in command or "shutdown" in command:
            speak("Shutting down the voice system.")
            break
        elif command:
            speak("Command not recognized.")
