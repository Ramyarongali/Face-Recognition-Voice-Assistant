import cv2
import mediapipe as mp
import speech_recognition as sr
import pyttsx3
import pyautogui
import datetime
import webbrowser
import os
import psutil

pyautogui.FAILSAFE = False

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

engine = pyttsx3.init()
r = sr.Recognizer()

def speak(text):
    print(f"🤖: {text}")
    engine.say(text)
    engine.runAndWait()

def list_all_commands():
    """Announce all available commands"""
    speak("Available commands: time, date, calculator, notepad, chrome, youtube, click, volume up, volume down, battery, weather, who is, what is, shutdown, restart, exit")

def face_login():
    cap = cv2.VideoCapture(0)
    detection = mp_face_detection.FaceDetection(min_detection_confidence=0.7)
    speak("Face login")
    count = 0
    while count < 3:
        ret, frame = cap.read()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = detection.process(rgb)
        if results.detections:
            count += 1
            mp_drawing.draw_detection(frame, results.detections[0])
            cv2.putText(frame, f"{count}/3", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        cv2.imshow('Super Assistant', frame)
        if cv2.waitKey(1) == 27: break
    cap.release()
    cv2.destroyAllWindows()
    speak("Super assistant ready!")
    list_all_commands()
    return True

def super_commands(cmd):
    cmd = cmd.lower()
    
    # BASIC
    if 'time' in cmd:
        speak(f"Time is {datetime.datetime.now().strftime('%I:%M %p')}")
    elif 'date' in cmd:
        speak(f"Today is {datetime.datetime.now().strftime('%B %d, %Y')}")
    
    # APPS
    elif 'calculator' in cmd:
        os.system('calc')
        speak("Calculator opened")
    elif 'notepad' in cmd:
        os.system('notepad')
        speak("Notepad opened")
    elif 'chrome' in cmd:
        os.startfile('chrome')
        speak("Chrome opened")
    
    # WEB
    elif 'youtube' in cmd:
        webbrowser.open('youtube.com')
    elif 'google' in cmd:
        webbrowser.open('google.com')
    
    # MOUSE
    elif 'click' in cmd:
        pyautogui.click()
        speak("Clicked!")
    elif 'double click' in cmd:
        pyautogui.doubleClick()
    
    # VOLUME
    elif 'volume up' in cmd:
        pyautogui.press('volumeup')
        speak("Volume up")
    elif 'volume down' in cmd:
        pyautogui.press('volumedown')
    elif 'mute' in cmd:
        pyautogui.press('volumemute')
    
    # SYSTEM
    elif 'battery' in cmd:
        battery = psutil.sensors_battery()
        speak(f"Battery {int(battery.percent)} percent")
    
    elif 'shutdown' in cmd:
        speak("Shutdown in 10 seconds")
        os.system('shutdown /s /t 10')
    
    elif 'restart' in cmd:
        os.system('shutdown /r /t 10')
        speak("Restarting")
    
    elif 'exit' in cmd:
        speak("Goodbye!")
        return False
    
    else:
        speak("Command not found. Say 'commands' for list")

def main():
    if face_login():
        while True:
            try:
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source)
                    audio = r.listen(source, timeout=5)
                cmd = r.recognize_google(audio).lower()
                print(f"🎤 You: {cmd}")
                
                if 'commands' in cmd:
                    list_all_commands()
                else:
                    super_commands(cmd)
                    
            except:
                pass

if __name__ == "__main__":
    main()
