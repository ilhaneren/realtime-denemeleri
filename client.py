import socketio
import threading
import time

sio = socketio.Client()
counter = 0  # Global sayaç

def send_messages():
    global counter
    while True:
        counter += 1
        message = f"Mesaj {counter}"
        print(f"Sunucuya gönderiliyor: {message}")
        sio.emit("mesaj", message)
        time.sleep(2)  # Her mesaj arasında 3 saniye bekle

@sio.event
def connect():
    print("Sunucuya bağlanıldı!")
    # Bağlantı sağlandıktan sonra mesaj gönderme thread'ini başlat
    thread = threading.Thread(target=send_messages)
    thread.daemon = True  # Ana program kapanınca thread de kapanır
    thread.start()

@sio.event
def disconnect():
    print("Sunucu bağlantısı kesildi.")

@sio.event
def cevap(data):
    print(f"Sunucudan gelen cevap: {data}")

if __name__ == '__main__':
    sio.connect('http://localhost:3000')
    sio.wait()
