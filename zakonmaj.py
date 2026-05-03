import json
import requests
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

API_TOKEN = "8683379649:AAHTgHUacYlv1w5_4EfqaLa7RIgVjkjU-4U"
GEMINI_API_KEY = "AIzaSyDkwH5QJIq8q5dmwZHT_-3t7iKXPOFzCKI"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# загружаем законы
with open("laws.json", "r", encoding="utf-8") as f:
    laws = json.load(f)


def ask_gemini(user_text):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

    prompt = f"""
Ты юридический ассистент.

Вот база законов:
{json.dumps(laws, ensure_ascii=False, indent=2)}

Сообщение пользователя:
"{user_text}"

Определи:
1. Нарушение
2. Раздел
3. Статью
4. Наказание

Отвечай строго в формате:
Нарушение: ...
Раздел: ...
Статья: ...
Наказание: ...

Если не найдено — напиши "Не найдено".
"""

    data = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    response = requests.post(url, json=data)
    result = response.json()

    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        return "Ошибка ИИ 😢"


@dp.message_handler()
async def handle_message(message: types.Message):
    answer = ask_gemini(message.text)
    await message.answer(answer)


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)