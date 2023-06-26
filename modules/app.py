from telethon import TelegramClient
from config import Config

client = TelegramClient(
    session="bot",
    api_id=Config["ApiID"],
    api_hash=Config["ApiHash"],
).start(
    bot_token=Config["Token"]
)
