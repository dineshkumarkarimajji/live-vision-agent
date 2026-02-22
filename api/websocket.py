import asyncio
from fastapi import WebSocket
from services.gemini_service import stream_response
from core.interrupt_manager import InterruptManager

manager = InterruptManager()

async def live_chat(websocket: WebSocket):
    await websocket.accept()

    async def stream_task(message):
        response = stream_response(message)

        for chunk in response:
            if chunk.text:
                await websocket.send_text(chunk.text)

    while True:
        user_message = await websocket.receive_text()

        manager.cancel_previous()

        task = asyncio.create_task(stream_task(user_message))
        manager.set_task(task)