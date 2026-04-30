import socketio
import time

# SocketIO istemcisi, otomatik yeniden bağlanma özellikleriyle oluşturuluyor.
sio = socketio.Client(
    reconnection=True,             # Otomatik yeniden bağlanmayı etkinleştirir
    reconnection_attempts=0,       # Sınırsız deneme (0 değeri)
    reconnection_delay=2           # Her deneme arasında 2 saniye bekler
)

@sio.event
def connect():
    print("Sunucuya bağlanıldı!")

@sio.event
def connect_error(data):
    print("Bağlantı kurulamadı, yeniden denenecek...")

@sio.event
def disconnect():
    print("Sunucudan bağlantı kesildi.")

@sio.on('message')
def on_message(data):
    print("\nGelen mesaj:", data)

def main():
    # server_url kısmını sunucunuzun IP adresiyle (örneğin, 'http://192.168.1.100:5000') güncelleyin.
    server_url = 'http://127.0.0.1:5000'
    while True:
        try:
            sio.connect(server_url)
            break  # Bağlantı sağlanırsa döngüden çıkılır.
        except Exception as e:
            print("Bağlantı hatası:", e)
            print("2 saniye sonra yeniden denenecek...")
            time.sleep(2)
    
    # Bağlantı sağlandığında kullanıcıdan alınan mesajları gönderiyoruz.
    while True:
        message = input("Göndermek istediğiniz mesajı yazın: ")
        sio.send(message)

if __name__ == '__main__':
    main()
