from fastapi import UploadFile, File
from services.speech_to_text import transcribe
from services.text_to_speech import speak

async def voice_endpoint(audio: UploadFile = File(...)):
    audio_bytes = await audio.read()

    text = transcribe(audio_bytes)
    reply_audio = speak(text)

    return {"transcription": text, "audio": reply_audio}