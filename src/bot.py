import os
from aiogram import Bot
from telethon import TelegramClient
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from .config import env, DATA_DIR

abot = Bot(
    token=env.BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)
tbot = TelegramClient(
    os.path.join(DATA_DIR, "tbot"),
    api_id=env.API_ID,
    api_hash=env.API_HASH,
)
