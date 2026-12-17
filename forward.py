import asyncio
from telethon import TelegramClient, events

api_id = 38556539
api_hash = "0ffc09cdfa1b832ebdf4f2a160bfe050"

# Source channel (jahan se signal aa rahe hain)
SOURCE = -1002389062071

# Target groups/channels jaha forward karna hai
TARGETS = [
    "New grp",  # apna group/channel ka naam ya ID yaha daalo
]

client = TelegramClient("forwarder", api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE))
async def handler(event):
    for target in TARGETS:
        try:
            # Ye asli Telegram "forward" hai — content wahi rehta hai,
            # origin bhi Telegram khud dikhata hai (forwarded from...)
            await client.forward_messages(target, event.message)
        except Exception as e:
            print("Error forwarding to", target, ":", e)
        await asyncio.sleep(2)

print("Running...")
client.start()
client.run_until_disconnected()