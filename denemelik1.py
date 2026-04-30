import socket
import threading
import time

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("Bağlantı kesildi.")
                break
            print("\nGelen mesaj:", data.decode())
        except Exception as e:
            print("Mesaj alınırken hata oluştu:", e)
            break

def send_messages(sock):
    while True:
        message = input("Göndermek istediğiniz mesajı yazın: ")
        try:
            sock.sendall(message.encode())
        except Exception as e:
            print("Mesaj gönderilemedi:", e)
            break

def start_chat_client(server_ip, server_port=5000):
    while True:
        try:
            print("Sunucuya bağlanmaya çalışılıyor...")
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect((server_ip, server_port))
            print("Bağlantı başarılı!")
            
            # Bağlantı sağlandığında gelen ve giden mesajlar için ayrı thread'ler oluşturuluyor
            r_thread = threading.Thread(target=receive_messages, args=(client,))
            s_thread = threading.Thread(target=send_messages, args=(client,))
            r_thread.start()
            s_thread.start()
            
            r_thread.join()  # Bağlantı sonlanırsa thread'lerin bitmesi bekleniyor
            break  # Bağlantı koptuysa dış döngüden çıkmak için
        except Exception as e:
            print("Bağlantı hatası:", e)
            print("2 saniye sonra tekrar deneniyor...")
            time.sleep(2)

if __name__ == '__main__':
    # server_ip kısmına sunucunun IP adresini girin.
    start_chat_client('127.0.0.1')
