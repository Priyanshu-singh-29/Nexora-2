import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import sys


# ------------------ ENGINE SETUP ------------------ #
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)


def speak(audio):
    print("Nexora:", audio)
    engine.say(audio)
    engine.runAndWait()


# ------------------ GREETING ------------------ #
def wishMe():
    hour = datetime.datetime.now().hour

    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("I am Nexora, your personal AI assistant. How can I help you?")


# ------------------ VOICE INPUT ------------------ #
def takeCommand():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            r.pause_threshold = 1
            audio = r.listen(source, timeout=5, phrase_time_limit=7)

    except Exception:
        speak("Microphone not detected.")
        return None

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return None

    except sr.RequestError:
        speak("Network error.")
        return None


# ------------------ EMAIL FUNCTION ------------------ #
def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()

        # 🔴 Replace with your credentials
        EMAIL = "your_email@gmail.com"
        PASSWORD = "your_app_password"

        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, to, content)
        server.quit()
        return True

    except Exception as e:
        print("Email Error:", e)
        return False


# ------------------ MAIN PROGRAM ------------------ #
if __name__ == "__main__":

    wishMe()

    while True:

        query = takeCommand()

        if not query:
            continue

        # -------- Wikipedia -------- #
        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            topic = query.replace("wikipedia", "").strip()

            try:
                result = wikipedia.summary(topic, sentences=2)
                speak("According to Wikipedia")
                speak(result)
            except wikipedia.exceptions.DisambiguationError:
                speak("Multiple results found. Please be more specific.")
            except wikipedia.exceptions.PageError:
                speak("No results found.")
            except Exception:
                speak("Something went wrong.")

        # -------- Websites -------- #
        elif 'open youtube' in query:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")

        elif 'open github' in query:
            webbrowser.open("https://github.com")
            speak("Opening GitHub")

        elif 'open leetcode' in query:
            webbrowser.open("https://leetcode.com")
            speak("Opening LeetCode")

        elif 'open google' in query:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        elif 'open stack overflow' in query:
            webbrowser.open("https://stackoverflow.com")
            speak("Opening Stack Overflow")

        # -------- Music -------- #
        elif 'play music' in query:
            music_dir = r'D:\Non Critical\songs\Favorite Songs2'

            if os.path.exists(music_dir):
                songs = os.listdir(music_dir)
                if songs:
                    os.startfile(os.path.join(music_dir, songs[0]))
                    speak("Playing music")
                else:
                    speak("No songs found.")
            else:
                speak("Music folder not found.")

        # -------- Time -------- #
        elif 'time' in query:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {current_time}")

        # -------- Open Folders -------- #
        elif 'open code' in query:
            path = r"C:\Priyanshu\coding\jarvis"
            if os.path.exists(path):
                os.startfile(path)
                speak("Opening code folder")
            else:
                speak("Folder not found.")

        elif 'open movie' in query:
            path = r"C:\Priyanshu\movie"
            if os.path.exists(path):
                os.startfile(path)
                speak("Opening movie folder")
            else:
                speak("Folder not found.")

        # -------- Email -------- #
        elif 'email to pc' in query:
            speak("What should I say?")
            content = takeCommand()

            if content:
                receiver = "priyanshusinghapjabdulkalam@gmail.com"
                if sendEmail(receiver, content):
                    speak("Email sent successfully.")
                else:
                    speak("Failed to send email.")

        # -------- Exit -------- #
        elif 'exit' in query or 'stop' in query or 'bye' in query:
            speak("Goodbye. Nexora signing off.")
            sys.exit()

        else:
            speak("Command not recognized.")