import socketio
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn
import asyncio

# ASGI uyumlu Socket.IO sunucusunu oluşturuyoruz
sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')

# FastAPI uygulamasını oluşturuyoruz
app = FastAPI()

# Socket.IO'yu FastAPI ile entegre ediyoruz
socket_app = socketio.ASGIApp(sio, other_asgi_app=app)

# Ana sayfa endpointi (index.html dosyasını döndürür)
@app.get("/")
async def get():
    with open("index2.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

# Socket.IO event tanımlamaları

@sio.event
async def connect(sid, environ):
    print("İstemci bağlandı:", sid)
    # Yeni kullanıcı bağlandığında tüm istemcilere mesaj gönderiyoruz.
    await sio.emit("message", "Yeni bir kullanıcı bağlandı.")

@sio.event
async def disconnect(sid):
    print("İstemci bağlantısı kesildi:", sid)
    await sio.emit("message", "Bir kullanıcı ayrıldı.")

@sio.event
async def message(sid, data):
    print(f"{sid} adlı istemciden gelen mesaj: {data}")
    # Burada 'skip_sid=sid' kullanarak, mesajı gönderen istemciye tekrar göndermiyoruz.
    await sio.emit("message", data, skip_sid=sid)

# Terminalden mesaj almak için asenkron fonksiyon
async def server_terminal_input():
    while True:
        message_input = await asyncio.get_event_loop().run_in_executor(None, input, "Sunucu mesajı: ")
        if message_input:
            await sio.emit("message", f"Sunucudan: {message_input}")

# Uygulama başlatıldığında terminal okuma görevini başlatıyoruz
@app.on_event("startup")
async def startup_event():
    asyncio.create_task(server_terminal_input())

if __name__ == "__main__":
    # 0.0.0.0 üzerinde çalıştırarak tüm ağ arayüzlerinden erişime açıyoruz.
    uvicorn.run(socket_app, host="0.0.0.0", port=8000)
