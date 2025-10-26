

from telethon import TelegramClient
from dotenv import load_dotenv
import asyncio, os
from pydantic import BaseModel
from loguru import logger

load_dotenv()


API_ID = int(os.environ.get("API_ID"))
API_HASH = os.environ.get("API_HASH")
CHAT_TITLE = os.environ.get("CHAT_TITLE")

class TelegramClientSettings(BaseModel):
    api_id: int
    api_hash: str
    chat_title: str

async def main():
    tele_settings = TelegramClientSettings(api_id=API_ID,api_hash=API_HASH,chat_title=CHAT_TITLE)
    async with TelegramClient("session", tele_settings.api_id, tele_settings.api_hash) as client:
        logger.info("Logged in!")
        # get all dialogs you can see (DMs, groups, channels)
        dialogs = await client.get_dialogs()

        # find the one that matches your visible title
        target = next((d for d in dialogs if d.name == tele_settings.chat_title), None)
        if not target:
            logger.debug(f"No chat found with title '{tele_settings.chat_title}'")
            logger.info("Here are your available chat titles:")
            for d in dialogs:
                logger.info(f"{d.name}")
            return

       
       # now iterate messages from that entity
        logger.info(f'Chat: {target.name}')
        async for msg in client.iter_messages(target.entity, limit=5):
            logger.info(f'{msg.sender_id}, ":", {msg.text}')

asyncio.run(main())
