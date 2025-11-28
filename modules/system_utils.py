"""
System Utilities Module
Handles time, date, screenshots, calculations, etc.
"""

import datetime
import pyautogui
import os
import math

def tell_time():
    """
    Returns current time in readable format
    """
    now = datetime.datetime.now()
    time = now.strftime("%I:%M %p")  # Example: 02:30 PM
    return time

def tell_date():
    """
    Returns current date and day
    """
    now = datetime.datetime.now()
    date = now.strftime("%B %d, %Y, %A")  # Example: November 17, 2025, Monday
    return date

def take_screenshot():
    """
    Takes a screenshot and saves it
    """
    try:
        # Create screenshots folder if it doesn't exist
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
        
        # Take screenshot
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshots/screenshot_{timestamp}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        
        print(f"Screenshot saved: {filename}")
        return filename
        
    except Exception as e:
        print(f"Screenshot error: {e}")
        return None

def calculate(expression):
    """
    Performs basic calculations with math functions
    Supports trigonometric functions in degrees
    """
    try:
        # Create a safe namespace with math functions
        # Convert trig functions to use degrees
        safe_dict = {
            'sin': lambda x: math.sin(math.radians(x)),
            'cos': lambda x: math.cos(math.radians(x)),
            'tan': lambda x: math.tan(math.radians(x)),
            'sqrt': math.sqrt,
            'pow': pow,
            'abs': abs,
            'pi': math.pi,
            'e': math.e,
            '__builtins__': {}  # Allow ** operator for power
        }
        
        # Calculate using eval with safe namespace
        result = eval(expression, safe_dict)
        return round(result, 2)  # Round to 2 decimal places
        
    except Exception as e:
        print(f"Calculation error: {e}")
        return "Error in calculation"

def create_note(text):
    """
    Creates a text file with the given content
    """
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"note_{timestamp}.txt"
        
        with open(filename, 'w') as file:
            file.write(text)
        
        print(f"Note saved: {filename}")
        return filename
        
    except Exception as e:
        print(f"Note creation error: {e}")
        return None