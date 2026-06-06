# AI Voice Assistant

An advanced Python-based AI Voice Assistant inspired by Google Assistant, Alexa, and Jarvis.

The assistant can open websites, launch desktop applications, perform searches, manage files, send emails, send WhatsApp messages, maintain conversation memory, and interact with Large Language Models (LLMs).

---

## Features

### Voice Interaction

* Speech-to-Text
* Text-to-Speech
* Wake Word Detection (Jarvis)
* Continuous Voice Commands

### AI Capabilities

* OpenAI Integration
* Conversation Memory
* Chat History Management
* Context-Aware Responses
* RAG (Retrieval-Augmented Generation) Support

### Browser Automation

* Open Google
* Open YouTube
* Open Gmail
* Open WhatsApp
* Open GitHub
* Open LinkedIn
* Open ChatGPT
* Open Maps
* Open Netflix
* Open Amazon
* Open Flipkart
* Open Spotify
* Open Reddit
* Open LeetCode
* Open GeeksForGeeks
* Open HackerRank

### Search Features

* Google Search
* YouTube Search
* GitHub Search
* StackOverflow Search
* Reddit Search
* Wikipedia Search
* Amazon Product Search
* Flipkart Product Search

### Desktop Automation

* Open Notepad
* Open Calculator
* Open Paint
* Open CMD
* Open PowerShell
* Open File Explorer
* Open VS Code
* Open Task Manager
* Open Settings
* Open Control Panel
* Open Downloads Folder
* Open Documents Folder

### System Controls

* Lock Computer
* Restart Computer
* Shutdown Computer
* Take Screenshot

### File Management

* Create Files
* Read Files
* Delete Files
* Rename Files
* Copy Files
* Move Files
* Create Folders
* Delete Folders
* Search Files

### Communication

* Send Emails
* Send WhatsApp Messages
* Send Attachments
* HTML Email Support

### Scheduling

* Daily Reminders
* Weekly Reminders
* One-Time Tasks
* Interval Tasks

### Vision Features

* Face Recognition
* Object Detection
* Screenshot Analysis
* Image Captioning

---

## Project Structure

```text
AI-Voice-Assistant/
│
├── ai/
├── assistant/
├── automation/
├── config/
├── database/
├── documents/
├── gui/
├── integrations/
├── memory/
├── speech/
├── vision/
│
├── app.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

### Clone Repository

```bash
git clone https://github.com/vamsivalluri-19/AI-Voice-Assistant.git
cd AI-Voice-Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=your_openai_key

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

NEWS_API_KEY=your_news_api_key
OPENWEATHER_API_KEY=your_weather_api_key
YOUTUBE_API_KEY=your_youtube_api_key
```

---

## Running the Assistant

```bash
python app.py
```

---

## Example Commands

```text
Open Google
Open YouTube
Open WhatsApp
Open Gmail
Open GitHub
Open VS Code

Search Google Python Tutorials
Search YouTube Spring Boot

What time is it?
What is today's date?

Take Screenshot

Lock Computer

Create Folder Projects
```

---

## Tech Stack

* Python
* OpenAI API
* PyAudio
* SpeechRecognition
* Pyttsx3
* APScheduler
* PyWhatKit
* OpenCV
* SQLite
* LangChain
* FAISS

---

## Future Enhancements

* GUI Dashboard
* Face Authentication
* Local LLM Support (Ollama)
* Smart Home Automation
* Multi-Agent Architecture
* Real-Time Web Search
* Mobile Companion App
* Voice Biometrics

---

## Author

Vamsi Valluri

GitHub:
https://github.com/vamsivalluri-19

LinkedIn:
https://www.linkedin.com/in/vamsi-valluri-445bab338/

---

## License

This project is licensed under the MIT License.
