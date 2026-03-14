
# Real-Time Multilingual Voice AI Agent
![System Architecture](architecture.png) 

This project implements a **voice-based AI agent for clinical appointment booking**.  
The agent accepts **voice input**, processes it using AI, and responds with a **voice reply**.

The system supports **English, Hindi, and Tamil**, maintains conversation memory, and prevents **double booking of doctor appointments**.

---

# Features

- Voice-based interaction
- Multilingual support (English, Hindi, Tamil)
- Speech-to-text using Whisper
- AI reasoning using Groq LLM
- Appointment scheduling system
- Conflict detection (prevents double booking)
- Conversation memory
- Text-to-speech voice response

---

# Architecture

Voice Input → Speech Recognition → Language Detection →  
LLM Reasoning → Tool Execution (Scheduler) →  
Text Response → Text-to-Speech → Voice Output

Architecture diagram:

![Architecture](architecture.png)

---

# Project Structure

```

voice-ai-agent
│
├── backend
│   ├── main.py
│   ├── agent.py
│   ├── scheduler.py
│   ├── memory.py
│   ├── latency_logger.py
│
├── speech
│   ├── speech_to_text.py
│   ├── text_to_speech.py
│   ├── language_detector.py
│
├── architecture.png
├── requirements.txt
└── README.md

````

---

# Setup & Run

## 1. Create Virtual Environment

```bash
python -m venv venv
````

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Run the Server

```bash
uvicorn backend.main:app --reload
```

---

## 4. Open API Interface

Open in browser:

```
http://127.0.0.1:8000/docs
```

Upload an audio file to test the voice AI agent.

---

# Example Request

Voice input:

```
"I want to book an appointment with the cardiologist tomorrow"
```

Response:

```
Appointment confirmed with Dr. Cardiologist at Tomorrow 10 AM
```

---

# Conflict Handling Example

First request:

```
Appointment confirmed with Dr. Cardiologist at Tomorrow 10 AM
```

Second request:

```
Doctor Cardiologist is not available at Tomorrow 10 AM
```

The system prevents **double booking**.

---

# Technologies Used

* Python
* FastAPI
* Whisper (Speech Recognition)
* Groq LLM
* gTTS (Text-to-Speech)

---

# Demo

Use the FastAPI interface to upload voice recordings and test multilingual appointment booking.

