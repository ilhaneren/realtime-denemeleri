import time
import socketio
import eventlet
import threading

# Kullanılacak namespace’ler:
namespace_chat = '/chat'
namespace_chat2 = '/chat2'

#####################################
#  Server1 – Sunucu (Server) Bölümü #
#####################################

sio_server = socketio.Server(cors_allowed_origins='*')
app = socketio.WSGIApp(sio_server)

@sio_server.on('connect', namespace=namespace_chat)
def connect_chat(sid, environ):
    print(f"[Server1 - /chat] Connection established: {sid}")

@sio_server.on('disconnect', namespace=namespace_chat)
def disconnect_chat(sid):
    print(f"[Server1 - /chat] Disconnected: {sid}")

@sio_server.on('chat_message', namespace=namespace_chat)
def chat_message_handler(sid, data):
    print(f"[Server1 - /chat] Received message: {data}")
    # İsteğe bağlı: Gelen mesaja cevap da verebilirsiniz
    sio_server.emit('chat_message', f"Server1 received: {data}", namespace=namespace_chat, to=sid)

@sio_server.on('connect', namespace=namespace_chat2)
def connect_chat2(sid, environ):
    print(f"[Server1 - /chat2] Connection established: {sid}")

@sio_server.on('disconnect', namespace=namespace_chat2)
def disconnect_chat2(sid):
    print(f"[Server1 - /chat2] Disconnected: {sid}")

@sio_server.on('chat_message', namespace=namespace_chat2)
def chat_message_handler2(sid, data):
    print(f"[Server1 - /chat2] Received message: {data}")
    # İsteğe bağlı: /chat2 üzerinden gelen mesaja cevap verebilirsiniz

def run_server():
    print("[Server1] Starting server on port 4000...")
    eventlet.wsgi.server(eventlet.listen(('', 4000)), app)

#####################################
# Server1 – İstemci (Client) Bölümü #
#####################################

# Server1, Server2’nin sunucusuna (port 3000) her iki namespace üzerinden bağlanacak.
sio_client = socketio.Client(reconnection=True)

@sio_client.on('connect', namespace=namespace_chat)
def client_connect_chat():
    print("[Server1 Client] Connected to Server2 on /chat.")

@sio_client.on('disconnect', namespace=namespace_chat)
def client_disconnect_chat():
    print("[Server1 Client] Disconnected from Server2 on /chat.")

@sio_client.on('chat_message', namespace=namespace_chat)
def client_chat_message(data):
    print(f"[Server1 Client /chat] Received from Server2: {data}")

@sio_client.on('connect', namespace=namespace_chat2)
def client_connect_chat2():
    print("[Server1 Client] Connected to Server2 on /chat2.")

@sio_client.on('disconnect', namespace=namespace_chat2)
def client_disconnect_chat2():
    print("[Server1 Client] Disconnected from Server2 on /chat2.")

@sio_client.on('chat_message', namespace=namespace_chat2)
def client_chat2_message(data):
    print(f"[Server1 Client /chat2] Received from Server2: {data}")

def run_client():
    while True:
        try:
            print("[Server1 Client] Trying to connect to Server2 on /chat and /chat2...")
            sio_client.connect('http://localhost:3000', namespaces=[namespace_chat, namespace_chat2], wait_timeout=5)
            break
        except Exception as e:
            print("[Server1 Client] Connection failed, retrying in 2 seconds. Error:", e)
            time.sleep(2)
    sio_client.wait()

def interactive_input():
    # Bu örnekte, Server1 konsolundan girilen mesajlar /chat üzerinden gönderiliyor.
    while not sio_client.connected:
        time.sleep(0.1)
    while True:
        msg = input("[Server1] Enter message to send on /chat: ")
        if msg:
            sio_client.emit('chat_message', msg, namespace=namespace_chat)

if __name__ == '__main__':
    server_thread = threading.Thread(target=run_server)
    server_thread.daemon = True
    server_thread.start()
    
    client_thread = threading.Thread(target=run_client)
    client_thread.daemon = True
    client_thread.start()
    
    interactive_input()
