import socketio
import eventlet

# Socket.IO sunucusunu oluşturuyoruz.
sio = socketio.Server(cors_allowed_origins='*')
app = socketio.WSGIApp(sio)

@sio.event
def connect(sid, environ):
    print(f"Bir istemci bağlandı: {sid}")

@sio.event
def disconnect(sid):
    print(f"İstemci bağlantıyı kesti: {sid}")

@sio.event
def mesaj(sid, data):
    print(f"Gelen mesaj: {data}")
    # Gelen mesaja cevap gönderiyoruz.
    sio.emit("cevap", "Mesajınız alındı!", to=sid)

if __name__ == '__main__':
    print("Sunucu 3000 portunda çalışıyor...")
    eventlet.wsgi.server(eventlet.listen(('', 3000)), app)
