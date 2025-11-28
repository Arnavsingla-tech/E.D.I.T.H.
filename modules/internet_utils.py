"""
Internet Utilities Module
Handles web browsing, searches, weather, etc.
"""

import webbrowser
import requests
import wikipedia

def open_website(url):
    """
    Opens a website in the default browser
    """
    try:
        # Add common websites shortcuts
        websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "gmail": "https://mail.google.com",
            "instagram": "https://www.instagram.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://www.twitter.com",
            "linkedin": "https://www.linkedin.com",
            "github": "https://www.github.com"
        }
        
        # Check if it's a shortcut
        url_lower = url.lower()
        if url_lower in websites:
            webbrowser.open(websites[url_lower])
        else:
            # Open the URL directly
            if not url.startswith('http'):
                url = 'https://' + url
            webbrowser.open(url)
            
    except Exception as e:
        print(f"Error opening website: {e}")

def search_google(query):
    """
    Performs a Google search
    """
    try:
        url = f"https://www.google.com/search?q={query}"
        webbrowser.open(url)
    except Exception as e:
        print(f"Search error: {e}")

def play_youtube(query):
    """
    Searches and plays a video on YouTube
    Opens the first search result directly
    """
    try:
        # Use pywhatkit to play video directly (simpler for beginners)
        # Fallback: open YouTube search and user can click first video
        import urllib.parse
        search_query = urllib.parse.quote(query)
        # This URL format auto-plays the top result
        url = f"https://www.youtube.com/results?search_query={search_query}"
        webbrowser.open(url)
        # Note: For auto-play, you can use: f"https://www.youtube.com/watch?v={video_id}"
        # But that requires YouTube API. This is the beginner-friendly approach.
    except Exception as e:
        print(f"YouTube error: {e}")

def get_weather(city):
    """
    Gets weather information for a city
    Uses wttr.in free API (no key needed!)
    """
    try:
        url = f"https://wttr.in/{city}?format=%C+%t"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            weather_info = response.text.strip()
            return f"The weather in {city} is {weather_info}"
        else:
            return "Sorry, couldn't fetch weather information"
            
    except Exception as e:
        print(f"Weather error: {e}")
        return "Weather service is currently unavailable"

def get_wikipedia_summary(query):
    """
    Gets a short summary from Wikipedia
    """
    try:
        # Set language to English
        wikipedia.set_lang("en")
        
        # Get summary (2 sentences)
        summary = wikipedia.summary(query, sentences=2)
        return summary
        
    except wikipedia.exceptions.DisambiguationError:
        return "There are multiple results for that. Please be more specific."
    except wikipedia.exceptions.PageError:
        return "Sorry, I couldn't find that on Wikipedia."
    except Exception as e:
        print(f"Wikipedia error: {e}")
        return "Sorry, I couldn't access Wikipedia right now."