import time
from chat_memory_ttl import add_messages, get_recent_messages

if __name__ == "__main__":
    user_id = "Aditya"

    add_messages(user_id,"hey watsapp")
    add_messages(user_id,"how are you?")
    add_messages(user_id,"what are you doing?")

    print("chat stored in redis.....:")
    messages = get_recent_messages(user_id)
    for i in messages:
        print("-",i)

    print(f"\nWaiting for time to delete .....")
    time.sleep(23)

    print("\n After TTL expired:")
    messages = get_recent_messages(user_id)
    print(messages)
