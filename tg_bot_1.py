from aiogram import Bot, Dispatcher, Router, types, F
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile
import asyncio, os
from tokens import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher()

lesson_1_router = Router()
dp.include_router(lesson_1_router)

@lesson_1_router.message(CommandStart())
async def start(message:types.Message):
    await message.answer("Salom!")

@lesson_1_router.message(F.text=='/test')
async def test(message:types.Message):
    await message.reply("Хорошо")
    # await message.answer_contact(phone_number="+996555604070", first_name="Oybek", last_name="Ibragimov")
    # await message.answer_location(40.705776328342246, 72.87987112574366)
    # await message.answer_dice(emoji="⚽")
    # await message.answer_dice(emoji="🏀")
    # await message.answer_dice(emoji="🎳")
    # await message.answer_dice(emoji="🎰")
    # await message.answer_dice(emoji="🎯")
    # await message.answer_dice(emoji="🎲")

    audio = FSInputFile("audio/01.mp3")
    await message.answer_audio(audio=audio)

async def on_startup():
    await bot.delete_webhook(drop_pending_updates=True)

async def main():
    await on_startup()
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())