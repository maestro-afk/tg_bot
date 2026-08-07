import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

# Замени строчку ниже на токен, который тебе дал @BotFather в Telegram
TOKEN = "YOUR_BOT_TOKEN"

dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    # Отвечает на команду /start
    await message.answer(f"Привет, {html.bold(message.from_user.full_name)}! Бот запущен и готов к работе.")


@dp.message()
async def echo_handler(message: Message) -> None:
    # Повторяет любое отправленное сообщение
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Неподдерживаемый тип сообщения.")


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен.")