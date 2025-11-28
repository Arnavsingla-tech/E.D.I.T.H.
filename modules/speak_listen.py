"""
Speech and Listening Module
Handles voice input and output
"""

import pyttsx3
import speech_recognition as sr
from config import VOICE_RATE, VOICE_VOLUME

def speak(text):
    """
    Makes the assistant speak the given text
    """
    try:
        print(f"Edith: {text}")
        # Initialize engine fresh each time to avoid threading issues
        engine = pyttsx3.init()
        engine.setProperty('rate', VOICE_RATE)
        engine.setProperty('volume', VOICE_VOLUME)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"Speech error: {e}")
        print(f"Edith (text only): {text}")

def listen():
    """
    Listens to user voice and converts it to text
    Returns the text or None if nothing heard
    """
    # Create recognizer object
    recognizer = sr.Recognizer()
    
    # Use microphone as source
    with sr.Microphone() as source:
        # Reduce noise
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            # Listen for audio
            audio = recognizer.listen(source, timeout=5)
            
            # Convert speech to text using Google's free service
            text = recognizer.recognize_google(audio)
            return text
            
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            speak("Sorry, there's an internet connection issue")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None