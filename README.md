# Gerçek Zamanlı İletişim Denemeleri

Socket.IO, FastAPI, Redis ve ham TCP soket kullanarak gerçek zamanlı iletişim senaryolarını keşfeden denemeler. Ayrıca ses yükleme için bir Spring Boot backend içerir.

## İçerik

### Python Denemeleri

| Dosya | Açıklama |
|-------|----------|
| `server.py` | Temel Socket.IO sunucusu |
| `server1.py` / `client1.py` | İki sunucu arasında çift namespace'li Socket.IO köprüsü |
| `serverr.py` | Redis pub/sub ile dağıtık görev işleyici sunucu |
| `Kılayınt.py` | Redis kuyruğuna görev gönderen istemci (RTT ölçümü) |
| `son.py` / `indexhtmlkullanan.py` | FastAPI + Socket.IO entegrasyonu |
| `fastapi1.py` / `fastapi2.py` | Socket.IO istemci denemeleri |
| `redislideneme.py` | Temel Redis bağlantı denemesi |
| `denemelik1.py` / `denemelik2.py` | Ham TCP soket sohbet uygulaması |
| `index.html` / `index2.html` | Socket.IO browser istemcisi |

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
