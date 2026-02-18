from aiogram import Bot, Dispatcher, types, executor
import logging
from bs4 import BeautifulSoup
import requests
from tokens import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)
logging.basicConfig(level=logging.INFO)

menu_buttons = [
    types.KeyboardButton("Роллы")
]

menu_keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True).add(*menu_buttons)

@dp.message_handler(commands='start')
async def start(message:types.Message):
    await message.answer("Здраствуйте", reply_markup=menu_keyboard)

@dp.message_handler(text="Роллы")
async def rolls(message:types.Message):
    await message.answer("Вот наши роллы:")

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
        
        await message.answer_photo(image, f"{name.text}\n{price.text}")

executor.start_polling(dp)