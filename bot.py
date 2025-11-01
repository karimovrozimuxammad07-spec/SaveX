import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = "7986621993:AAF2AumvbW-y0Bhrwc7Z1tEA7oIk7-dts0w"

ydl_opts = {
    "outtmpl": "downloads/%(id)s.%(ext)s",
    "format": "best[height<=480]/best",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Отправь ссылку на видео!")

async def handle_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    await update.message.reply_text("Скачиваю...")
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            
        with open(filename, "rb") as f:
            await update.message.reply_video(f, caption="Готово!")
        
        os.remove(filename)
        
    except Exception as e:
        await update.message.reply_text(f"Ошибка: {e}")

def main():
    os.makedirs("downloads", exist_ok=True)
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_url))
    app.run_polling()

if __name__ == "__main__":
    main()