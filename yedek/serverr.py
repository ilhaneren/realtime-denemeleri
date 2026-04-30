# server.py
import socketio
from fastapi import FastAPI
import uvicorn
import sys
import asyncio
import random

# ASGI uyumlu Socket.IO sunucusunu oluşturuyoruz, tüm kaynaklara izin veriyoruz.
sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins="*")
app = FastAPI()
sio_app = socketio.ASGIApp(sio, other_asgi_app=app)

port = None

# Gelen görevlerin saklanacağı asenkron kuyruk.
task_queue = asyncio.Queue()

@sio.event
async def connect(sid, environ):
    print(f"Port {port} üzerinde bir client bağlandı. SID: {sid}", flush=True)

@sio.event
async def fakeInput(sid, data):
    print(f"Port {port} - Gelen veri (işleme kuyruğuna alınıyor): {data}", flush=True)
    await task_queue.put((sid, data))

async def process_tasks():
    """Kuyruğa alınan görevleri sırayla işleyen arka plan görev fonksiyonu."""
    while True:
        sid, data = await task_queue.get()
        processing_time = random.uniform(2, 5)
        print(f"Port {port} - İşlem başladı. Beklenen süre: {processing_time:.2f} saniye. Veri: {data}", flush=True)
        await asyncio.sleep(processing_time)
        if "value" in data:
            data["value"] += 10
        print(f"Port {port} - İşlem tamamlandı. Sonuç: {data}", flush=True)
        task_queue.task_done()

# FastAPI startup olayına görev işleyicisini ekliyoruz.
@app.on_event("startup")
async def startup_event():
    asyncio.create_task(process_tasks())

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python server.py <port>")
        sys.exit(1)
    port = int(sys.argv[1])
    print(f"Sunucu {port} üzerinde başlatılıyor...", flush=True)
    uvicorn.run(sio_app, host="127.0.0.1", port=port)
