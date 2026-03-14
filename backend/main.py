from fastapi import FastAPI, UploadFile, File
import uuid
import shutil

from speech.speech_to_text import transcribe_audio
from speech.text_to_speech import text_to_speech
from backend.agent import run_agent
from backend.latency_logger import log_latency

app = FastAPI()


@app.post("/voice")
async def voice_endpoint(file: UploadFile = File(...)):

    temp_file = f"temp_{uuid.uuid4()}.mp3"

    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Speech → Text
    user_text, language = transcribe_audio(temp_file)

    # Run AI agent
    agent_response = run_agent(user_text, language)

    # Text → Speech
    audio_file = text_to_speech(agent_response, language)

    log_latency()

    return {
        "detected_language": language,
        "user_text": user_text,
        "agent_response": agent_response,
        "audio_file": audio_file
    }