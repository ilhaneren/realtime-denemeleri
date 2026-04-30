import asyncio
import random
import json
import redis.asyncio as aioredis
import sys

SERVER_ID = None

async def process_tasks(redis_client):
    while True:
        task = await redis_client.blpop("global_queue", timeout=0)
        if task:
            _, task_data = task
            try:
                data = json.loads(task_data)
            except Exception as e:
                print("JSON parse error:", e)
                continue

            client_id = data.get("client_id", "Unknown")
            original_value = data.get("value", 0)
            msg_id = data.get("msg_id", "N/A")
            print(f"[Server {SERVER_ID}] Task from client {client_id[:8]}: msg_id: {msg_id[:8]}, value: {original_value}", end="; ")

            processing_time = random.uniform(2, 5)
            await asyncio.sleep(processing_time)

            data["value"] = original_value + 10
            data["server"] = SERVER_ID
            processed_value = data["value"]

            print(f"Processed to {processed_value} in {processing_time:.2f} sec")
            channel = f"processed_channel:{client_id}"
            await redis_client.publish(channel, json.dumps(data))

async def main():
    redis_client = aioredis.from_url("redis://127.0.0.1:6379", decode_responses=True)
    await process_tasks(redis_client)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python server.py <server_id>")
        sys.exit(1)
    SERVER_ID = sys.argv[1]
    print(f"Starting Server {SERVER_ID}")
    asyncio.run(main())
