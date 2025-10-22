

from telethon import TelegramClient
from dotenv import load_dotenv
import asyncio, os

load_dotenv()

API_ID = os.environ.get("API_ID")
API_HASH = os.environ.get("API_HASH")
CHAT_TITLE = os.environ.get("CHAT_TITLE")

async def main():
    async with TelegramClient("session", API_ID, API_HASH) as client:
        print("Logged in!")

        # get all dialogs you can see (DMs, groups, channels)
        dialogs = await client.get_dialogs()

        # find the one that matches your visible title
        target = next((d for d in dialogs if d.name == CHAT_TITLE), None)
        if not target:
            print(f'No chat found with title "{CHAT_TITLE}"')
            print("Here are your available chat titles:")
            for d in dialogs:
                print("-", d.name)
            return

        # now iterate messages from that entity
        print(f'`Chat: {target.name}')
        async for msg in client.iter_messages(target.entity, limit=5):
            print(msg.sender_id, ":", msg.text)

asyncio.run(main())