# 🤖 EDITH - Voice Assistant

A simple, beginner-friendly voice assistant built with Python for CSE students!

## 📁 Project Structure

```
edith-assistant/
│
├── main.py                    # Main file - run this!
├── config.py                  # Configuration & API keys
├── requirements.txt           # Required packages
│
└── modules/
    ├── speak_listen.py        # Voice input/output
    ├── system_utils.py        # Time, date, screenshots, etc.
    ├── internet_utils.py      # Web browsing, searches, weather
    └── ai_handler.py          # OpenAI integration
```

## ✨ Features

- 🎤 **Voice Recognition** - Listens to your commands
- 🔊 **Voice Output** - Speaks responses
- ⏰ **Time & Date** - Tells current time and date
- 🌐 **Open Websites** - YouTube, Google, Gmail, Instagram, etc.
- 🔍 **Google Search** - Search anything on Google
- 🎥 **YouTube** - Play videos by voice command
- 🌤️ **Weather** - Get weather for any city
- 📸 **Screenshots** - Take and save screenshots
- 🧮 **Calculator** - Basic math calculations
- 📚 **Wikipedia** - Get quick summaries
- 🤖 **AI-Powered** - Uses OpenAI to understand commands

## 🛠️ Installation

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed.

### Step 2: Create Project Folder
```bash
mkdir edith-assistant
cd edith-assistant
```

### Step 3: Create the folder structure
```bash
mkdir modules
mkdir screenshots
```

### Step 4: Copy all the files
- Copy `main.py` to the main folder
- Copy `config.py` to the main folder
- Copy `requirements.txt` to the main folder
- Copy all module files to the `modules` folder

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note for Windows users**: If you face issues installing PyAudio, download the wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install it manually:
```bash
pip install PyAudio‑0.2.11‑cp39‑cp39‑win_amd64.whl
```

### Step 6: Get OpenAI API Key
1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Go to API Keys section
4. Create a new API key
5. Copy the key

### Step 7: Add API Key
Open `config.py` and replace:
```python
OPENAI_API_KEY = "your-openai-api-key-here"
```
with your actual key:
```python
OPENAI_API_KEY = "sk-proj-abc123xyz..."
```

## ▶️ How to Run

```bash
python main.py
```

That's it! The assistant will start listening.

## 🎯 Example Commands

Try saying:
- "What time is it?"
- "Tell me today's date"
- "Open YouTube"
- "Search for Python tutorials"
- "What's the weather in Delhi?"
- "Take a screenshot"
- "Calculate 25 plus 17"
- "Play Despacito on YouTube"
- "Tell me about Python programming"
- "Exit" (to quit)

## 📝 How It Works

1. **You speak** → Microphone captures your voice
2. **Speech to Text** → Converts voice to text using Google's API
3. **AI Processing** → Sends text to OpenAI to understand intent
4. **Get Action** → OpenAI returns a JSON with the action to perform
5. **Execute** → Python executes the action (open website, search, etc.)
6. **Respond** → Assistant speaks the response

## 🔧 Customization

### Change Voice Speed
In `config.py`:
```python
VOICE_RATE = 180  # Increase = faster, Decrease = slower
```

### Add New Websites
In `modules/internet_utils.py`, add to the `websites` dictionary:
```python
websites = {
    "youtube": "https://www.youtube.com",
    "mynewsite": "https://www.mynewsite.com"  # Add this
}
```

### Add New Commands
1. Add a new function in the appropriate module
2. Update the system prompt in `modules/ai_handler.py`
3. Add the action handler in `main.py`'s `execute_action()` function

## 🐛 Common Issues

### Microphone Not Working
- Check if your microphone is connected
- Try running as administrator
- Check microphone permissions

### "No module named..." Error
```bash
pip install [module-name]
```

### OpenAI API Error
- Check if your API key is correct in `config.py`
- Make sure you have credits in your OpenAI account
- Check your internet connection

## 💡 Tips for Beginners

- Read the comments in each file to understand what's happening
- Start by reading `main.py` to see the flow
- Modify one thing at a time and test
- Use `print()` statements to debug
- Google any errors you encounter

## 📚 Learning Resources

- [Python Official Docs](https://docs.python.org/3/)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Speech Recognition Guide](https://realpython.com/python-speech-recognition/)

## ⚠️ Important Notes

- You need an internet connection for speech recognition and OpenAI
- OpenAI API is paid, but new accounts get free credits
- Keep your API key secret, don't share it!
- The assistant uses your default microphone

## 🎓 Made for B.Tech CSE Students

This project is designed to be simple and educational. Feel free to:
- Modify the code
- Add new features
- Use it for your projects
- Share with classmates

Happy coding! 🚀
