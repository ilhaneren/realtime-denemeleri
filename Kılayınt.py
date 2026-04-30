import asyncio
import random
import json
import uuid
import time
from datetime import datetime
import redis.asyncio as aioredis

async def send_tasks(redis_client, client_id):
    while True:
        msg_id = str(uuid.uuid4())
        send_time = time.time()  # Gönderim zamanı epoch formatında
        task = {
            "msg_id": msg_id,
            "send_time": send_time,
            "value": random.randint(0, 100),
            "client_id": client_id
        }
        await redis_client.lpush("global_queue", json.dumps(task))
        print(f"[{client_id[:8]}] Sent: msg_id: {msg_id[:8]}, value: {task['value']}")
        await asyncio.sleep(1)

async def listen_results(redis_client, client_id):
    channel = f"processed_channel:{client_id}"
    pubsub = redis_client.pubsub()
    await pubsub.subscribe(channel)
    print(f"[{client_id[:8]}] Subscribed to channel: {channel}")
    while True:
        message = await pubsub.get_message(ignore_subscribe_messages=True, timeout=1)
        if message and message["data"]:
            try:
                result = json.loads(message["data"])
            except Exception as e:
                print("Error parsing message:", e)
                continue
            # RTT hesaplama: şu anki zaman ile gönderim zamanı farkı
            rtt = time.time() - result.get("send_time", time.time())
            print(f"[{client_id[:8]}] Result from Server {result.get('server')}: msg_id: {result.get('msg_id')[:8]}, value: {result['value']}, RTT: {rtt:.2f} sec")
        await asyncio.sleep(0.1)

async def main():
    redis_client = aioredis.from_url("redis://127.0.0.1:6379", decode_responses=True)
    client_id = str(uuid.uuid4())
    print("Client ID:", client_id)
    await asyncio.gather(
        send_tasks(redis_client, client_id),
        listen_results(redis_client, client_id)
    )

if __name__ == "__main__":
    asyncio.run(main())
