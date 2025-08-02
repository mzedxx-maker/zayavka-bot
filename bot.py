import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    user = update.effective_user
    message = update.message.text if update.message else "Media yoki boshqa turdagi xabar"
    print(f"Xabar: {message} | User: {user}")
    await context.bot.send_message(chat_id=chat_id, text="Zayavkangiz qabul qilindi!")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, handle_message))
app.run_polling()