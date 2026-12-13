import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚘 CAR OWNER FINDER\n\n"
        "ગાડીનો નંબર અથવા Spinny Stock ID મોકલો.\n\n"
        "ગુજરાતી | हिंदी | English\n\n"
        "અમે જાહેર માહિતી શોધવામાં મદદ કરીશું."
    )

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text.strip()

    await update.message.reply_text(
        f"🔍 તમારી શોધ: {query}\n\n"
        "જાહેર Spinny લિસ્ટિંગ શોધવાની સુવિધા "
        "હજુ જોડવાની બાકી છે.\n\n"
        "ખાનગી મોબાઇલ નંબર ઉપલબ્ધ નથી."
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, search))
    app.run_polling()

if __name__ == "__main__":
    main()
