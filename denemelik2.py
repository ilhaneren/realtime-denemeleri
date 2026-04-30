import socket
import threading

def handle_client(conn, addr):
    print(f"{addr} ile bağlantı kuruldu.")

    def receive_messages():
        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    print("Bağlantı kesildi.")
                    break
                print("\nGelen mesaj:", data.decode())
            except Exception as e:
                print("Mesaj alınırken hata oluştu:", e)
                break

    def send_messages():
        while True:
            message = input("Göndermek istediğiniz mesajı yazın: ")
            try:
                conn.sendall(message.encode())
            except Exception as e:
                print("Mesaj gönderilemedi:", e)
                break

    # Gelen ve giden mesajlar için ayrı iş parçacıkları başlatılıyor
    r_thread = threading.Thread(target=receive_messages)
    s_thread = threading.Thread(target=send_messages)
    r_thread.start()
    s_thread.start()

    r_thread.join()
    s_thread.join()
    conn.close()
    print(f"{addr} ile bağlantı sonlandırıldı.")

def start_chat_server(host='192.168.160.94', port=5000):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(1)
    print(f"Sunucu {host}:{port} adresinde dinleniyor...")
    while True:
        conn, addr = server.accept()
        # Yeni bir bağlantı geldiğinde chat oturumu başlatılıyor
        client_thread = threading.Thread(target=handle_client, args=(conn, addr))
        client_thread.start()

if __name__ == '__main__':
    start_chat_server()
