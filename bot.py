import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8524732097:AAGbJiwansEt1wAPiRGbL2RIYWHzR-9kjFc"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("Yokoso watashino wa botto desu!")

@dp.message(F.text)
async def echo_handler(message: Message):
    await message.answer(message.text)

async def main():
    print("bot ishga tushdi ✅")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
