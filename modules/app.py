from telethon import TelegramClient
from config import Config, BotConfig

client = TelegramClient(
    session=BotConfig.session_name,
    api_id=BotConfig.api_id,
    api_hash=BotConfig.ai_hash,
).start(
    bot_token=BotConfig.bot_token
)
