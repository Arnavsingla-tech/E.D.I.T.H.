"""
EDITH - Voice Assistant
Main file that runs the assistant
"""

# Import all our custom modules
from modules.speak_listen import listen, speak
from modules.ai_handler import get_ai_response
from modules.system_utils import tell_time, tell_date, take_screenshot, calculate
from modules.internet_utils import open_website, search_google, get_weather, play_youtube, get_wikipedia_summary
import json

def execute_action(response):
    """
    Takes the AI response and performs the correct action
    """
    try:
        # Convert AI response to dictionary
        data = json.loads(response)
        action = data.get("action", "")
        
        # Check what action to perform
        if action == "tell_time":
            time = tell_time()
            speak(f"The time is {time}")
            
        elif action == "tell_date":
            date = tell_date()
            speak(f"Today's date is {date}")
            
        elif action == "open_website":
            url = data.get("url", "")
            if url:  # Validate parameter exists
                speak(f"Opening {data.get('name', 'website')} for you")
                open_website(url)
            else:
                speak("Sorry, I need a website URL")
            
        elif action == "search_web":
            query = data.get("query", "")
            if query:  # Validate parameter exists
                speak(f"Searching for {query}")
                search_google(query)
            else:
                speak("Sorry, what should I search for?")
            
        elif action == "weather":
            city = data.get("city", "Delhi")
            weather = get_weather(city)
            speak(weather)
            
        elif action == "screenshot":
            speak("Taking screenshot for you")
            take_screenshot()
            
        elif action == "calculate":
            expression = data.get("expression", "")
            if expression:  # Validate parameter exists
                result = calculate(expression)
                speak(f"The answer is {result}")
            else:
                speak("Sorry, what should I calculate?")
            
        elif action == "play_youtube":
            query = data.get("query", "")
            if query:  # Validate parameter exists
                speak(f"Playing {query} on YouTube for you")
                play_youtube(query)
            else:
                speak("Sorry, what should I play?")
            
        elif action == "wikipedia":
            query = data.get("query", "")
            if query:  # Validate parameter exists
                summary = get_wikipedia_summary(query)
                speak(summary)
            else:
                speak("Sorry, what should I search on Wikipedia?")
            
        elif action == "create_note":
            text = data.get("text", "")
            if text:  # Validate parameter exists
                from modules.system_utils import create_note
                filename = create_note(text)
                speak(f"Note created successfully")
            else:
                speak("Sorry, what should I write in the note?")
            
        elif action == "speak":
            text = data.get("text", "")
            if text:  # Validate parameter exists
                speak(text)
            
        else:
            speak("I'm not sure how to do that yet")
            
    except Exception as e:
        print(f"Error: {e}")
        speak("Sorry, I couldn't process that request")

def main():
    """
    Main function - runs the assistant in a loop
    """
    speak("Hello! I am Edith, your voice assistant. How can I help you?")
    
    while True:
        # Listen to user
        print("\nListening...")
        query = listen()
        
        if query:
            print(f"You said: {query}")
            
            # Check if user wants to exit
            if "exit" in query.lower() or "quit" in query.lower() or "bye" in query.lower():
                speak("Goodbye! Have a great day!")
                break
            
            # Acknowledge the command
            speak("Sure, let me help you with that")
            
            # Send query to AI and get response
            print("Processing...")
            ai_response = get_ai_response(query)
            
            # Execute the action
            execute_action(ai_response)
        else:
            print("Couldn't hear you. Please try again.")
            speak("I didn't catch that. Could you please repeat?")

# Run the assistant
if __name__ == "__main__":
    main()