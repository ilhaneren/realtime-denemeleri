# client.py
import socketio
import time
import random
from datetime import datetime

def create_connection(name, url):
    sio = socketio.Client()

    @sio.event
    def connect():
        print(f"{name} ({url}) ile bağlantı sağlandı.")

    @sio.event
    def connect_error(data):
        print(f"{name} bağlantısında hata: {data}")

    try:
        # websocket-client yüklü değilse polling yöntemiyle çalışır
        sio.connect(url, transports=['polling'])
    except Exception as e:
        print(f"{name} bağlantısında hata: {e}")
    time.sleep(1)  # Bağlantının tam kurulması için kısa bekleme
    return sio

# Sunucu bilgileri: isim ve URL
servers = [
    {"name": "Server1", "url": "http://127.0.0.1:3001"},
    {"name": "Server2", "url": "http://127.0.0.1:3002"},
    {"name": "Server3", "url": "http://127.0.0.1:3003"}
]

connections = {}
server_order = []
for server in servers:
    connections[server["name"]] = create_connection(server["name"], server["url"])
    server_order.append(server["name"])

current_index = 0

def send_fake_input():
    global current_index
    fake_data = {
        "timestamp": str(datetime.now()),
        "value": random.randint(0, 100)
    }
    # Sırayla bir sunucuya veri gönderiyoruz
    server_name = server_order[current_index]
    sio = connections[server_name]
    print("Client, sahte veriyi gönderiyor:", fake_data, "->", server_name)
    try:
        if sio.connected:
            sio.emit('fakeInput', fake_data)
            print(f"{server_name} adlı sunucuya gönderildi.")
        else:
            print(f"{server_name} bağlantısı aktif değil, gönderilemedi.")
    except Exception as e:
        print(f"{server_name} için mesaj gönderilemedi: {e}")
    current_index = (current_index + 1) % len(server_order)

if __name__ == '__main__':
    try:
        while True:
            send_fake_input()
            time.sleep(2)
    except KeyboardInterrupt:
        print("Client kapatılıyor...")
        for sio in connections.values():
            sio.disconnect()
