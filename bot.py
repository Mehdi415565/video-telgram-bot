import asyncio
import logging
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import yt_dlp
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
API_TOKEN = os.getenv("API_TOKEN")
logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("YouTube link yuboring 🎥")
@dp.message()
async def download_video(message: Message):
    url = message.text
    if "youtube.com" not in url and "youtu.be" not in url:
        await message.answer("❌ Faqat YouTube link yuboring")
        return
    await message.answer("⏳ Yuklanmoqda...")
    ydl_opts = {
        "format": "best[ext=mp4]",
        "outtmpl": "video.%(ext)s",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        for file in os.listdir():
            if file.startswith("video"):
                await message.answer_video(open(file, "rb"))
                os.remove(file)
                break
    except Exception as e:
        await message.answer("❌ Video yuklab bo‘lmadi")
async def main():
    await dp.start_polling(bot)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")
def run_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    server.serve_forever()
if __name__ == "__main__":
    threading.Thread(target=run_server).start()
    asyncio.run(main())
