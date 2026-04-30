import time
import socketio
import eventlet
import threading

namespace_chat = '/chat'
namespace_chat2 = '/chat2'

#####################################
#  Server2 – Sunucu (Server) Bölümü #
#####################################

sio_server = socketio.Server(cors_allowed_origins='*')
app = socketio.WSGIApp(sio_server)

@sio_server.on('connect', namespace=namespace_chat)
def connect_chat(sid, environ):
    print(f"[Server2 - /chat] Connection established: {sid}")

@sio_server.on('disconnect', namespace=namespace_chat)
def disconnect_chat(sid):
    print(f"[Server2 - /chat] Disconnected: {sid}")

@sio_server.on('chat_message', namespace=namespace_chat)
def chat_message_handler(sid, data):
    print(f"[Server2 - /chat] Received message: {data}")
    # Gelen mesaja /chat namespace'i üzerinden cevap verelim.
    sio_server.emit('chat_message', f"Server2 received: {data}", namespace=namespace_chat, to=sid)

@sio_server.on('connect', namespace=namespace_chat2)
def connect_chat2(sid, environ):
    print(f"[Server2 - /chat2] Connection established: {sid}")

@sio_server.on('disconnect', namespace=namespace_chat2)
def disconnect_chat2(sid):
    print(f"[Server2 - /chat2] Disconnected: {sid}")

@sio_server.on('chat_message', namespace=namespace_chat2)
def chat_message_handler2(sid, data):
    print(f"[Server2 - /chat2] Received message: {data}")
    # İsteğe bağlı olarak cevap verebilirsiniz.

def run_server():
    print("[Server2] Starting server on port 3000...")
    eventlet.wsgi.server(eventlet.listen(('', 3000)), app)

#####################################
# Server2 – İstemci (Client) Bölümü #
#####################################

# Server2, Server1’in sunucusuna (port 4000) her iki namespace üzerinden bağlanacak.
sio_client = socketio.Client(reconnection=True)

@sio_client.on('connect', namespace=namespace_chat)
def client_connect_chat():
    print("[Server2 Client] Connected to Server1 on /chat.")

@sio_client.on('disconnect', namespace=namespace_chat)
def client_disconnect_chat():
    print("[Server2 Client] Disconnected from Server1 on /chat.")

@sio_client.on('chat_message', namespace=namespace_chat)
def client_chat_message(data):
    print(f"[Server2 Client /chat] Received from Server1: {data}")

@sio_client.on('connect', namespace=namespace_chat2)
def client_connect_chat2():
    print("[Server2 Client] Connected to Server1 on /chat2.")

@sio_client.on('disconnect', namespace=namespace_chat2)
def client_disconnect_chat2():
    print("[Server2 Client] Disconnected from Server1 on /chat2.")

@sio_client.on('chat_message', namespace=namespace_chat2)
def client_chat2_message(data):
    print(f"[Server2 Client /chat2] Received from Server1: {data}")

def run_client():
    while True:
        try:
            print("[Server2 Client] Trying to connect to Server1 on /chat and /chat2...")
            sio_client.connect('http://localhost:4000', namespaces=[namespace_chat, namespace_chat2], wait_timeout=5)
            break
        except Exception as e:
            print("[Server2 Client] Connection failed, retrying in 2 seconds. Error:", e)
            time.sleep(2)
    sio_client.wait()

def interactive_input():
    # Server2 için iki ayrı kanal sunuyoruz: 
    # - /chat üzerinden Server1'e gelen mesajlara cevap vermek,
    # - /chat2 üzerinden kendi mesajlarımızı göndermek.
    while not sio_client.connected:
        time.sleep(0.1)
    while True:
        choice = input("[Server2] Choose namespace (1 for /chat, 2 for /chat2): ")
        if choice == '1':
            msg = input("[Server2] Enter message to send on /chat: ")
            if msg:
                sio_client.emit('chat_message', msg, namespace=namespace_chat)
        elif choice == '2':
            msg = input("[Server2] Enter message to send on /chat2: ")
            if msg:
                sio_client.emit('chat_message', msg, namespace=namespace_chat2)

if __name__ == '__main__':
    server_thread = threading.Thread(target=run_server)
    server_thread.daemon = True
    server_thread.start()
    
    client_thread = threading.Thread(target=run_client)
    client_thread.daemon = True
    client_thread.start()
    
    interactive_input()
