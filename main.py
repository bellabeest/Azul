import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ChatJoinRequestHandler, ContextTypes
import os

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Hello! I will automatically approve join requests in the channel/group. Make sure I am an Admin.")

async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.chat_join_request.chat
    user = update.chat_join_request.from_user
    try:
        await context.bot.approve_chat_join_request(chat.id, user.id)
        logging.info(f"Approved {user.id} in {chat.id}")
    except Exception as e:
        logging.error(e)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(ChatJoinRequestHandler(approve))
    app.run_polling()

if __name__ == "__main__":
    main()
