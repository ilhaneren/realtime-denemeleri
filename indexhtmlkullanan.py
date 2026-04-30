import socketio
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn

# ASGI uyumlu Socket.IO sunucusunu oluşturuyoruz
sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')

# FastAPI uygulamasını oluşturuyoruz
app = FastAPI()

# Socket.IO'yu FastAPI ile entegre ediyoruz
socket_app = socketio.ASGIApp(sio, other_asgi_app=app)

# Ana sayfa endpointi (index.html dosyasını döndürür)
@app.get("/")
async def get():
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

# Socket.IO event tanımlamaları

@sio.event
async def connect(sid, environ):
    print("İstemci bağlandı:", sid)
    await sio.emit("message", "Yeni bir kullanıcı bağlandı.")

@sio.event
async def disconnect(sid):
    print("İstemci bağlantısı kesildi:", sid)
    await sio.emit("message", "Bir kullanıcı ayrıldı.")

@sio.event
async def message(sid, data):
    print(f"{sid} adlı istemciden gelen mesaj: {data}")
    # Mesajı tüm bağlı istemcilere gönderiyoruz
    await sio.emit("message", data)

if __name__ == "__main__":
    uvicorn.run(socket_app, host="0.0.0.0", port=8000)
