from google.cloud import speech

speech_client = speech.SpeechClient()

def transcribe(audio_bytes):
    audio = speech.RecognitionAudio(content=audio_bytes)
    config = speech.RecognitionConfig(language_code="en-US")

    response = speech_client.recognize(config=config, audio=audio)
    return response.results[0].alternatives[0].transcript