from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Привет! Я работаю внутри Docker-контейнера! 🐳")

@router.message()
async def echo_handler(message: Message):
    await message.answer(f"Ты написал: {message.text}")