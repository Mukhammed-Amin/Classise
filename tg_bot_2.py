from aiogram import Bot, Dispatcher, types, Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
import sqlite3, asyncio, time
from tokens import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

lesson_2_router = Router()
dp.include_router(lesson_2_router)

connect = sqlite3.connect("data_bases/Users.db")
cursor = connect.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS user(
               id INTEGER PRIMARY KEY,
               tg_id VARCHAR(255),
               first_name VARCHAR(255),
               last_name VARCHAR(255),
               username VARCHAR(255),
               created_at VARCHAR(255)
)""")

cursor.execute("""CREATE TABLE IF NOT EXISTS application(
               id INTEGER PRIMARY KEY,
               tg_id VARCHAR(255),
               full_name VARCHAR(255),
               phone_number VARCHAR(255),
               direction VARCHAR(255),
               created_at VARCHAR(255)
)""")

start_buttons = types.ReplyKeyboardMarkup(
    keyboard = [
        [types.KeyboardButton(text="О нвс"), types.KeyboardButton(text="Адрес")],
        [types.KeyboardButton(text="Курсы"), types.KeyboardButton(text="Подать заявку")]
    ],
    resize_keyboard=True
)


@lesson_2_router.message(CommandStart())
async def start(message:types.Message):
    tg_id = str(message.from_user.id)

    cursor.execute("SELECT * FROM user WHERE tg_id = ?", (tg_id,))
    data = cursor.fetchone()

    if not data:
        cursor.execute("INSERT INTO user(tg_id, first_name, last_name, username, created_at) VALUES(?, ?, ?, ?, ?)",
                       (tg_id,
                        message.from_user.first_name,
                        message.from_user.last_name,
                        message.from_user.username,
                        time.ctime()))
        connect.commit()

    await message.answer("Hello!", reply_markup=start_buttons)


class ApplicationState(StatesGroup):
    phone_number = State()
    direction = State()

@lesson_2_router.message(F.text=="Подать заявку")
async def application(message:types.Message, state:FSMContext):
    await message.answer("Напишите ваш номер:")
    await state.set_state(ApplicationState.phone_number)

@lesson_2_router.message(ApplicationState.phone_number)
async def get_phone_number(message:types.Message, state:FSMContext):
    await state.update_data(phone_number=message.text)

    await message.answer("Какое направление вас интересует? ")
    await state.set_state(ApplicationState.direction)

@lesson_2_router.message(ApplicationState.direction)
async def get_direction(message:types.Message, state:FSMContext):
    await state.update_data(direction=message.text)

    data = await state.get_data()
    phone = data.get("phone_number")
    direction = data.get("direction")

    cursor.execute("INSERT INTO application(tg_id, full_name, phone_number, direction, created_at) VALUES(?, ?, ?, ?, ?)",
                   (message.from_user.id,
                    message.from_user.full_name,
                    phone,
                    direction,
                    time.asctime()))
    connect.commit()

    result= f"""Full name: {message.from_user.full_name}
ID: {message.from_user.id}
Phone: {phone}
Direction: {direction}
Time: {time.asctime()}"""

    await message.answer(result)


async def on_startup():
    await bot.delete_webhook(drop_pending_updates=True)

async def main():
    await on_startup()
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())