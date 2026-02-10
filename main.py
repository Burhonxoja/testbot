import os
import openai
from aiogram import Bot, Dispatcher, executor, types
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

user_data = {}

def ai(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content


@dp.message_handler(commands=["start"])
async def start(m: types.Message):
    user_data[m.from_user.id] = {}
    await m.answer("Salom 👋\nNishangizni yozing (masalan: Targetolog):")


@dp.message_handler(lambda m: m.from_user.id in user_data and "niche" not in user_data[m.from_user.id])
async def niche(m: types.Message):
    user_data[m.from_user.id]["niche"] = m.text
    await m.answer("Qaysi xizmatni sotasiz?")


@dp.message_handler(lambda m: "service" not in user_data[m.from_user.id])
async def service(m: types.Message):
    user_data[m.from_user.id]["service"] = m.text
    await m.answer("O‘rtacha narxingiz qancha?")


@dp.message_handler(lambda m: "price" not in user_data[m.from_user.id])
async def price(m: types.Message):
    user_data[m.from_user.id]["price"] = m.text
    await m.answer("Asosiy muammoingiz nima? (lead / sotuv / kontent)")


@dp.message_handler(lambda m: "problem" not in user_data[m.from_user.id])
async def problem(m: types.Message):
    user_data[m.from_user.id]["problem"] = m.text
    d = user_data[m.from_user.id]

    prompt = f"""
    You are a marketing strategist.

    Niche: {d['niche']}
    Service: {d['service']}
    Price: {d['price']}
    Problem: {d['problem']}

    Give:
    1. Positioning advice
    2. Simple sales funnel
    3. 3 UTP ideas
    """

    result = ai(prompt)
    await m.answer("🚀 Analiz tayyor:\n\n" + result)


if __name__ == "__main__":
    executor.start_polling(dp)