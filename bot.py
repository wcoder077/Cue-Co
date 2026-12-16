import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand
from dotenv import load_dotenv

# feedback.py reads FEEDBACK_CHAT_ID when it is imported, so .env must be loaded first.
load_dotenv()

import feedback
from ai import GeminiEngine
from architect import PromptArchitect
from bot import messages
from bot.handlers import router

COMMANDS = [
    BotCommand(command="start", description="Botni boshlash"),
    BotCommand(command="new", description="Yangi prompt yaratish"),
    BotCommand(command="materials", description="Materiallarni ko‘rish / tozalash"),
    BotCommand(command="reference", description="Matnli namuna qo‘shish"),
    BotCommand(command="cancel", description="Joriy jarayonni bekor qilish"),
    BotCommand(command="taklif", description="Taklif yoki shikoyat yuborish"),
    BotCommand(command="help", description="Qo‘llanma"),
    BotCommand(command="commands", description="Barcha buyruqlar"),
]


async def setup_bot_profile(bot: Bot) -> None:
    """The "/" menu and the text shown in an empty chat before /start."""
    try:
        await bot.set_my_commands(COMMANDS)
        await bot.set_my_description(messages.BOT_DESCRIPTION)
        await bot.set_my_short_description(messages.BOT_SHORT_DESCRIPTION)
    except TelegramAPIError:
        logging.warning("Could not update bot commands/description", exc_info=True)


async def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN .env faylida topilmadi.")
    bot = Bot(token=token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dispatcher = Dispatcher(storage=MemoryStorage())
    dispatcher["architect"] = PromptArchitect(GeminiEngine())
    dispatcher.include_router(feedback.router)  # birinchi bo‘lishi kerak
    dispatcher.include_router(router)
    logging.info("Prompter Telegram bot is starting")
    await bot.delete_webhook(drop_pending_updates=False)
    await setup_bot_profile(bot)
    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    asyncio.run(main())
