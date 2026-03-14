from gtts import gTTS
import uuid

def text_to_speech(text, language):

    if language == "hi":
        lang_code = "hi"

    elif language == "ta":
        lang_code = "ta"

    else:
        lang_code = "en"

    filename = f"response_{uuid.uuid4()}.mp3"

    tts = gTTS(
        text=text,
        lang=lang_code,
        slow=False
    )

    tts.save(filename)

    return filename