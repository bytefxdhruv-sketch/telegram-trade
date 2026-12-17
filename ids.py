from telethon.sync import TelegramClient

api_id = 38556539
api_hash = "0ffc09cdfa1b832ebdf4f2a160bfe050"

with TelegramClient("forwarder", api_id, api_hash) as client:
    for d in client.iter_dialogs():
        if d.is_group or d.is_channel:
            print(d.id, d.name)