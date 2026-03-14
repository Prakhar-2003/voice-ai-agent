import whisper

model = whisper.load_model("base")

def transcribe_audio(file_path):

    result = model.transcribe(
        file_path,
        task="transcribe"
    )

    text = result["text"].strip()
    language = result["language"]

    return text, language