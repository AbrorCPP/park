from requests import get
from environs import Env
from aiogram import Bot, Dispatcher
from aiogram.types.message import Message
import asyncio
import logging

env = Env()
env.read_env()

TOKEN = env.str('WEATHER_TOKEN')
BOT_TOKEN = env.str('BOT_TOKEN')
dp = Dispatcher()
bot = Bot(token=BOT_TOKEN)

@dp.message(lambda message: message.text == "/start")
async def start(message: Message):
    text = "===Assalomu aleykum===\n"
    text += "===OB-Havoni aniqlivchi botimizga hush kelibsiz===\n"
    text += "===Kerak bo'lgan shahar nomini kiriting==="
    await message.answer(text = text)

@dp.message()
async def find_city(message: Message):
    try:
        city_name = message.text.capitalize()
        URL = "https://api.openweathermap.org/data/2.5/weather"
        PARAMS = {
            'q': city_name,
            'appid': TOKEN,
            'lang': 'eng',
            'units': 'metric',
        }

        response = get(URL,params=PARAMS)

        data = response.json() # fson->python
        temp = data['main']['temp']
        tempmin = data['main']['temp_min']
        tempmax = data['main']['temp_max']
        pressure = data['main']['pressure']
        humidity = data['main']['humidity']

        text = "-"*50
        text += f"\n=== Bogun {city_name.capitalize()}da ===\n"
        text += f"\n=== Harorat {temp} °C ==="
        text += f"\n=== Maksimal harorat {tempmax} °C ==="
        text += f"\n=== Minimal harorat {tempmin} °C ===\n"
        text += f"\n=== Bosim {pressure} hPa ==="
        text += f"\n=== Namlik {humidity} % ===\n"
        text += "-"*50
        print(text)
        await message.answer(text = text)
    except:
        await message.answer("Bunday shahar mavjud emas!")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

asyncio.run(main())