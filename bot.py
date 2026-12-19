import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import aiohttp

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "🎵 Салом! Қўшиқ номини ёзинг, мен қидириб бераман."
    )

@dp.message()
async def search_music(message: types.Message):
    query = message.text.strip()
    url = "https://itunes.apple.com/search"
    params = {"term": query, "entity": "song", "limit": 5}

    async with aiohttp.ClientSession() as session:
        async with session.get(url, params=params) as response:
            data = await response.json(content_type=None)

    results = data.get("results", [])
    if not results:
        await message.answer("Қўшиқ топилмади. Бошқа ном ёзинг.")
        return

    for song in results:
        title = song.get("trackName", "Номаълум")
        artist = song.get("artistName", "Номаълум")
        link = song.get("trackViewUrl")
        if link:
            keyboard = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="🎧 Тинглаш", url=link)]
            ])
            await message.answer(
                f"🎵 {title}\n👤 {artist}", reply_markup=keyboard
            )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
