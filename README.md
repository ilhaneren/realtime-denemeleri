# Gerçek Zamanlı İletişim Denemeleri

Socket.IO, FastAPI, Redis ve ham TCP soket kullanarak gerçek zamanlı iletişim senaryolarını keşfeden denemeler. Ayrıca ses yükleme için bir Spring Boot backend içerir.

## İçerik

### Python Denemeleri

| Dosya | Açıklama |
|-------|----------|
| `server.py` | Temel Socket.IO sunucusu (eventlet, port 3000) |
| `client.py` | Sunucuya thread ile periyodik mesaj gönderen Socket.IO istemcisi |
| `client1.py` | Çift namespace'li (`/chat`, `/chat2`) Socket.IO sunucu + istemci köprüsü |
| `fastapi1.py` | Otomatik yeniden bağlanma (reconnection) yapılandırmalı Socket.IO istemcisi |
| `fastapi2.py` | FastAPI + async Socket.IO sunucusu (CORS middleware ile) |
| `indexhtmlkullanan.py` | `index.html`'i servis eden FastAPI + Socket.IO sunucusu |
| `denemelik1.py` / `denemelik2.py` | Ham TCP soket sohbet uygulaması (istemci / sunucu) |
| `redislideneme.py` | Temel Redis get/set denemesi |
| `Kılayınt.py` | Redis kuyruğuna (`lpush`) görev gönderip pub/sub kanalından sonuçları dinleyen asyncio istemcisi — RTT ölçümü yapar |
| `index.html` / `index2.html` | Socket.IO tarayıcı istemcileri |
| `main.js` | Node.js `socket.io-client` denemesi |

### Spring Boot Backend (`audiorecorderbackend/`)

Tarayıcıdan ses dosyası yüklemek için minimal REST API.

- `POST /uploadAudio` — Multipart ses dosyası kabul eder

```bash
cd audiorecorderbackend
./gradlew bootRun
```

## Gereksinimler

```bash
pip install python-socketio eventlet fastapi uvicorn redis
```
