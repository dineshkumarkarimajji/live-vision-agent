import google.genai as genai
from core.config import client

async def analyze_image(prompt, image_bytes, mime_type):

    image_part = genai.types.Part.from_bytes(
        data=image_bytes,
        mime_type=mime_type,
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            image_part
        ]
    )

    return response.text