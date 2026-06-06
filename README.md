# AI Voice Assistant

An advanced Python-based AI Voice Assistant inspired by Google Assistant, Alexa, and Jarvis.

The assistant can open websites, launch desktop applications, perform searches, manage files, send emails, send WhatsApp messages, maintain conversation memory, perform AI-powered conversations, and interact with Large Language Models (LLMs).

---

# Features

## Voice Interaction

* Speech-to-Text
* Text-to-Speech
* Wake Word Detection (Jarvis)
* Continuous Voice Commands
* Hands-Free Operation

## AI Capabilities

* OpenAI Integration
* Conversation Memory
* Context-Aware Responses
* Chat History Management
* Retrieval-Augmented Generation (RAG)
* Intelligent Query Handling
* Smart Command Routing

## Browser Automation

### Open Websites

* Google
* YouTube
* Gmail
* WhatsApp
* GitHub
* LinkedIn
* Instagram
* Facebook
* Twitter/X
* Reddit
* ChatGPT
* Gemini
* Claude
* Perplexity
* Hugging Face
* Kaggle
* Netflix
* Spotify
* Amazon
* Flipkart
* LeetCode
* GeeksForGeeks
* HackerRank
* StackOverflow
* Coursera
* Udemy
* Khan Academy
* AWS
* Azure
* Docker
* Kubernetes
* Naukri
* Indeed
* Glassdoor
* Notion
* Trello
* Jira
* Zoom
* Google Meet

### Search Features

* Google Search
* YouTube Search
* GitHub Search
* StackOverflow Search
* Reddit Search
* Wikipedia Search
* Hugging Face Search
* Kaggle Search
* PyPI Search
* NPM Search
* Amazon Search
* Flipkart Search
* Google Maps Search

---

# Desktop Automation

* Open Notepad
* Open Calculator
* Open Paint
* Open CMD
* Open PowerShell
* Open VS Code
* Open File Explorer
* Open Downloads Folder
* Open Documents Folder
* Open Pictures Folder
* Open Videos Folder
* Open Task Manager
* Open Settings
* Open Control Panel
* Open Files

---

# System Controls

* Lock Computer
* Restart Computer
* Shutdown Computer
* Take Screenshot
* Open Folders
* Manage Files

---

# File Management

* Create Files
* Read Files
* Update Files
* Delete Files
* Rename Files
* Copy Files
* Move Files
* Create Folders
* Delete Folders
* Search Files
* View File Information

---

# Communication

## Email Automation

* Send Emails
* Send HTML Emails
* Send Attachments
* SMTP Support

## WhatsApp Automation

* Send Instant Messages
* Send Scheduled Messages
* Send Images
* Group Messaging Support

---

# Scheduling System

* One-Time Reminders
* Daily Reminders
* Weekly Reminders
* Interval Tasks
* Task Management

---

# Vision Features

* Face Recognition
* Object Detection
* Image Captioning
* Screenshot Analysis

---

# Project Structure

```text
AI-Voice-Assistant/
│
├── ai/
│   ├── embeddings.py
│   ├── llm_service.py
│   ├── memory_services.py
│   ├── prompt_engine.py
│   └── rag_service.py
│
├── assistant/
│   ├── assistant.py
│   ├── command_router.py
│   ├── conversation_manager.py
│   ├── orchestrator.py
│   └── wake_word.py
│
├── automation/
│   ├── browser_control.py
│   ├── desktop_control.py
│   ├── email_service.py
│   ├── file_manager.py
│   ├── scheduler.py
│   └── whatsapp.py
│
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

---

# Installation

## Clone Repository

```bash
git clone https://github.com/vamsivalluri-19/AI-Voice-Assistant.git

cd AI-Voice-Assistant
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Upgrade pip

```bash
python -m pip install --upgrade pip
```

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# Manual Package Installation

## Core AI

```bash
pip install openai
pip install python-dotenv
pip install langchain
pip install langchain-community
pip install faiss-cpu
```

## Voice Packages

```bash
pip install SpeechRecognition
pip install pyttsx3
pip install pyaudio
```

### If PyAudio Fails (Windows)

```bash
pip install pipwin
pipwin install pyaudio
```

## Wake Word

```bash
pip install pvporcupine
```

## Browser Automation

```bash
pip install pywhatkit
pip install pyautogui
pip install keyboard
```

## Scheduling

```bash
pip install apscheduler
```

## Database

```bash
pip install sqlalchemy
pip install psycopg2-binary
```

## Computer Vision

```bash
pip install opencv-python
pip install pillow
pip install numpy
```

## OCR

```bash
pip install pytesseract
```

Install Tesseract OCR separately.

## Face Recognition

```bash
pip install cmake
pip install dlib
pip install face_recognition
```

## PDF Processing

```bash
pip install pypdf
pip install pymupdf
```

## APIs

```bash
pip install requests
pip install google-api-python-client
pip install google-auth
pip install google-auth-oauthlib
pip install google-auth-httplib2
```

---

# Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_email_app_password

SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

NEWS_API_KEY=your_news_api_key

OPENWEATHER_API_KEY=your_openweather_api_key

YOUTUBE_API_KEY=your_youtube_api_key

DATABASE_URL=sqlite:///assistant.db
```

---

# Running the Assistant

```bash
python app.py
```

Expected Output:

```text
AI Assistant Started
Listening for wake word...
```

---

# Example Voice Commands

## Browser Commands

```text
Open Google
Open YouTube
Open WhatsApp
Open Gmail
Open GitHub
Open LinkedIn
Open Netflix
Open Amazon
Open Flipkart
Open ChatGPT
```

## Search Commands

```text
Search Google Python Tutorials

Search YouTube Spring Boot

Search GitHub AI Projects

Search Wikipedia Machine Learning
```

## Desktop Commands

```text
Open Notepad

Open Calculator

Open Paint

Open VS Code

Open Downloads
```

## System Commands

```text
Take Screenshot

Lock Computer

Restart Computer

Shutdown Computer
```

## Utility Commands

```text
What time is it?

What is today's date?

Create Folder Projects
```

---

# Tech Stack

### Programming Language

* Python

### AI

* OpenAI API
* LangChain
* FAISS

### Voice

* SpeechRecognition
* PyAudio
* Pyttsx3
* Porcupine Wake Word

### Automation

* PyWhatKit
* PyAutoGUI

### Vision

* OpenCV
* Face Recognition
* Pillow

### Database

* SQLite
* PostgreSQL
* SQLAlchemy

### Scheduling

* APScheduler

---

# Future Enhancements

* GUI Dashboard
* Face Authentication Login
* Local LLM Support (Ollama)
* Multi-Agent Architecture
* Smart Home Automation
* Real-Time Web Search
* Voice Biometrics
* Mobile Application
* Cloud Synchronization
* Personal Knowledge Base

---

# Author

**Vamsi Valluri**

GitHub:
https://github.com/vamsivalluri-19

LinkedIn:
https://www.linkedin.com/in/vamsi-valluri-445bab338/

---

# Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

# License

This project is licensed under the MIT License.

---

# Star the Repository

If you find this project useful, please consider giving it a ⭐ on GitHub.
