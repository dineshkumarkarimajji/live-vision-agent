from core.config import client

def stream_response(prompt):
    return client.models.generate_content_stream(
        model="gemini-2.5-flash",
        contents=prompt
    )

def generate_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text