from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import asyncio

from animator import generate_animation
from streamer import start_black_stream, stream_video
from config import BOT_TOKEN

async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    name = update.message.text.strip()

    if not name:
        return

    if len(name) > 20:
        await update.message.reply_text("❌ Name too long (max 20 chars)")
        return

    await update.message.reply_text(f"✍ Writing **{name}** on YouTube Live...",
                                    parse_mode="Markdown")

    loop = asyncio.get_running_loop()
    video = await loop.run_in_executor(None, generate_animation, name)
    await loop.run_in_executor(None, stream_video, video)

def main():
    start_black_stream()

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))

    print("✅ Telegram bot started")
    app.run_polling()

if __name__ == "__main__":
    main()
