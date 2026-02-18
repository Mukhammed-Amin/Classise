from aiogram import Bot, Dispatcher, Router, types, F
from aiogram.filters import CommandStart
from bs4 import BeautifulSoup
import asyncio, requests
from tokens import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher()

sushi_time_router = Router()
dp.include_router(sushi_time_router)

keyboard_buttons = [
        [types.InlineKeyboardButton(text="Роллы",
            callback_data=f"Rolls")]
    ]

keyboard = types.InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)

@sushi_time_router.message(CommandStart())
async def start(message:types.Message):
    await message.answer("Salom!", reply_markup=keyboard)

@sushi_time_router.callback_query(F.data.startswith("Ro"))
async def rolls(callback: types.CallbackQuery):
    await callback.answer("Вот наши роллы:")

    url = "https://sushi-time.kg/product-category/rolls/"
    response = requests.get(url=url)
    soup = BeautifulSoup(response.text, 'lxml')

    rolls_names = soup.find_all('h3', class_ = "woocommerce-loop-product__title")
    rolls_prices = soup.find_all('span', class_ = "woocommerce-Price-amount amount")
    rolls_images = soup.find_all('div', class_ = "product-image")

    for name, price, image_conteiner in zip(rolls_names, rolls_prices, rolls_images):
        img_tag = image_conteiner.find('img')
        if img_tag:
            image = img_tag.get('src')

        await callback.message.answer_photo(
    photo=image,
    caption=f"Название: {name.text}\nЦена: {price.text}"
)

        await callback.answer()  #

async def on_startup():
    await bot.delete_webhook(drop_pending_updates=True)

async def main():
    await on_startup()
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())