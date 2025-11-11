from __future__ import annotations
import subprocess
import threading
import time
from typing import Any, cast

import redis
from redis.client import PubSub

type RedisProcess = subprocess.Popen[bytes]

# Flag to control the listener thread
stop_listening = threading.Event()


def _decode(value: bytes | str | None) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, str):
        return value
    if value is None:
        raise ValueError("Redis returned no data")
    return str(value)


# Start Redis server locally (this will run as a subprocess)
def start_redis_server() -> RedisProcess:
    process = subprocess.Popen(["redis-server"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(0.5)  # Give Redis server a second to start up
    return process


# Stop the Redis server
def stop_redis_server(process: RedisProcess) -> None:
    process.terminate()
    process.wait()


def real_time_data(r: redis.Redis) -> None:
    r.set("page_views", 0)
    r.incr("page_views")
    r.incr("page_views")
    page_views_raw = cast(bytes | str | None, r.get("page_views"))
    page_views = _decode(page_views_raw)
    print(f"Page views: {page_views}")


def task_queue(r: redis.Redis) -> None:
    r.rpush("task_queue", "task1")
    r.rpush("task_queue", "task2")
    r.rpush("task_queue", "task3")

    task_raw = cast(bytes | str | None, r.lpop("task_queue"))
    task = _decode(task_raw)
    print(f"Processing task: {task}")


def redis_set(r: redis.Redis) -> None:
    r.sadd("unique_users", "user1")
    r.sadd("unique_users", "user2")
    r.sadd("unique_users", "user1")  # Duplicate, will not be added

    unique_users = r.smembers("unique_users")
    if not isinstance(unique_users, set):
        raise RuntimeError("Redis returned an asynchronous result; expected set")
    decoded_users = [_decode(user) for user in unique_users]
    print(f"Unique users: {decoded_users}")


def expiring_data(r: redis.Redis) -> None:
    r.set("session_token", "abc123", ex=3600)  # Expires in 1 hour
    session_token_raw = cast(bytes | str | None, r.get("session_token"))
    session_token = _decode(session_token_raw)
    print(f"Session token: {session_token} (will expire in 1 hour)")


def pub_sub_messaging(r: redis.Redis) -> None:
    stop_listening.clear()

    def message_handler(message: dict[str, Any]) -> None:
        data = _decode(cast(bytes | str | None, message.get("data")))
        print(f"Received message: {data}")

    def listen_for_messages() -> None:
        pubsub = cast(PubSub, r.pubsub())  # type: ignore[no-untyped-call]
        pubsub.subscribe("my-channel")  # type: ignore[no-untyped-call]
        while not stop_listening.is_set():
            message = cast(dict[str, Any] | None, pubsub.get_message(timeout=1.0))
            if message and message.get("type") == "message":
                message_handler(message)

    # Start a thread to listen for messages
    listener_thread = threading.Thread(target=listen_for_messages)
    listener_thread.start()

    # Give the listener a moment to start up
    time.sleep(0.5)

    # Simulate sending a message to the channel
    r.publish("my-channel", "Hello, Redis!")

    # Allow some time for the message to be processed
    time.sleep(0.5)

    stop_listening.set()
    listener_thread.join()


def main() -> None:
    # Start the Redis server
    redis_process = start_redis_server()

    # Connect to the locally started Redis server
    r = redis.Redis(host="localhost", port=6379, db=0)

    # Example 1: Real-Time Data - Using Redis as a Counter
    real_time_data(r)

    # Example 2: Using Redis Lists for Real-Time Task Queues
    task_queue(r)

    # Example 3: Using Redis Sets to Track Unique Items
    redis_set(r)

    # Example 4: Handling Expiring Data
    expiring_data(r)

    # Example 5: Pub/Sub Messaging with Redis
    pub_sub_messaging(r)

    # Stop the Redis server
    stop_redis_server(redis_process)
    print("Redis server stopped.")


if __name__ == "__main__":
    main()
