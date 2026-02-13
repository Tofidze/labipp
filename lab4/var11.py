from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import requests

API_TOKEN = "8327337284:AAE0H744mr_Xv1DQjhz0YF5IyqMbRCjQ42c"
NEWS_API_KEY = "dc75f7a71a7f432980a2ee4ed95212cf"

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

def get_news(topic=None):
    if topic:
        url = f'https://newsapi.org/v2/everything?q={topic}&language=en&sortBy=publishedAt&apiKey={NEWS_API_KEY}'
    else:
        url = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}'

    response = requests.get(url)
    data = response.json()

    if data.get("status") != "ok":
        return f"Ошибка API: {data.get('message')}"

    articles = data.get('articles', [])

    if not articles:
        return "Новостей не найдено."

    news_list = [
        f"{a.get('title')}\n{a.get('url')}"
        for a in articles[:5]
    ]

    return "\n\n".join(news_list)


@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.reply("Привет! Я новостной бот. Используй /news или /search <тема>.")

@dp.message_handler(commands=['news'])
async def news(message: types.Message):
    news_text = get_news()
    await message.reply(news_text)

@dp.message_handler(commands=['search'])
async def search(message: types.Message):
    topic = message.get_args()
    if not topic:
        await message.reply("Укажи тему для поиска, например: /search технологии")
        return
    news_text = get_news(topic)
    await message.reply(news_text)

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
