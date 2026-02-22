from fastapi import FastAPI, WebSocket
from api.websocket import live_chat
from api.vision import vision_endpoint
# from api.voice import voice_endpoint
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/")
def root():
    return {"status": "Live Agent Running 🚀"}

@app.websocket("/live")
async def websocket_endpoint(websocket: WebSocket):
    await live_chat(websocket)

app.post("/vision")(vision_endpoint)
# app.post("/voice")(voice_endpoint)

@app.get("/chat", response_class=HTMLResponse)
def chat_page():
    with open("frontend/index.html") as f:
        return f.read()