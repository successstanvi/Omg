import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from animator import generate_animation
from streamer import start_black_stream, stream_video
from config import BOT_TOKEN

async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()
    await update.message.reply_text(f"✍ Writing {name} on YouTube Live...")
    video = generate_animation(name)
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, stream_video, video)

async def main():
    start_black_stream()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
