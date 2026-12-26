import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎨 CC Anime", callback_data="anime")],
        [InlineKeyboardButton("🔥 CC Vibrant", callback_data="vibrant")],
        [InlineKeyboardButton("🌑 CC Dark", callback_data="dark")],
        [InlineKeyboardButton("💎 CC Cinematic", callback_data="cinematic")]
    ]
    await update.message.reply_text(
        "🔥 Bienvenue sur VØRIX 4K PRO\nChoisis ton CC Effect :",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def effect(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        f"🎨 Effet choisi : {query.data}\nEnvoie une vidéo pour continuer."
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(effect))
app.run_polling()
