import socketio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import asyncio
import threading

# FastAPI uygulaması ve CORS middleware ekleniyor.
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tüm originlere izin veriyoruz.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Socket.IO sunucusu (tüm originlere izin)
sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins=["*"])
socket_app = socketio.ASGIApp(sio, other_asgi_app=app)

@sio.event
async def connect(sid, environ):
    print(f"Client connected: {sid}")
    await sio.emit('message', 'Hoş geldiniz!', to=sid)

@sio.event
async def message(sid, data):
    print(f"Mesaj from {sid}: {data}")
    await sio.emit('message', data)

@sio.event
async def disconnect(sid):
    print(f"Client disconnected: {sid}")

def admin_input(loop):
    while True:
        msg = input("Server admin mesajı: ")
        asyncio.run_coroutine_threadsafe(sio.emit('message', msg), loop)

@app.on_event("startup")
async def startup_event():
    loop = asyncio.get_event_loop()
    threading.Thread(target=admin_input, args=(loop,), daemon=True).start()

if __name__ == '__main__':
    uvicorn.run(socket_app, host='127.0.0.1', port=5000)
