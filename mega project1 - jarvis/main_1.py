import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text) 
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "stop" in c.lower():
        speak("Shutting down, goodbye!")
        exit()

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    while True:
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
                word = recognizer.recognize_google(audio)
                print(f"You said: {word}")

                if word.lower() == "gotu":
                    speak("Yes?")

                    with sr.Microphone() as source:
                        print("gotu active, listening for command...")
                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                        command = recognizer.recognize_google(audio)
                        print(f"Command received: {command}")
                        processCommand(command)  # ✅ only calls if command exists

        except Exception as e:
            print("Error: {0}".format(e))
