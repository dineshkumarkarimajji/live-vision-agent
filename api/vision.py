from fastapi import UploadFile, File, Form
from services.vision_service import analyze_image

async def vision_endpoint(prompt: str = Form(...), image: UploadFile = File(...)):
    image_bytes = await image.read()
    result = await analyze_image(prompt, image_bytes, image.content_type)
    return {"response": result}