
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎨 Effets vidéo", callback_data="effects")],
        [InlineKeyboardButton("✨ Qualité HD / 4K", callback_data="quality")]
    ]
    await update.message.reply_text(
        "🎬 Bienvenue dans Video Editor Bot !\n\n"
        "Envoie une vidéo et choisis ton effet.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "effects":
        keyboard = [
            [InlineKeyboardButton("🔥 Smooth", callback_data="Smooth")],
            [InlineKeyboardButton("⚡ Velocity", callback_data="Velocity")],
            [InlineKeyboardButton("🎞️ Chill Reverse", callback_data="Chill Reverse")]
        ]
        await query.edit_message_text(
            "🎨 Choisis ton effet :",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif query.data == "quality":
        await query.edit_message_text(
            "✨ Envoie une vidéo pour continuer."
        )

    else:
        await query.edit_message_text(
            f"🎨 Effet choisi : {query.data}\n"
            "Envoie une vidéo pour continuer."
        )

async def video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Vidéo reçue !\n"
        "Le traitement vidéo sera bientôt disponible."
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.VIDEO, video))

    app.run_polling()

if __name__ == "__main__":
    main()
