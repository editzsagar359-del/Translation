from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext, CallbackQueryHandler
from googletrans import Translator

translator = Translator()

BOT_TOKEN = "8300852956:AAH2KaBXnnKhqh6m3AqyBq4VwU45IUxbGwU"

def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "🌏 Welcome to Advanced Google Translate Bot!\nSend me any text and I'll translate it.\n\nUse /translate_to <language_code> <text> for specific translations."
    )

def translate(update: Update, context: CallbackContext):
    try:
        text = update.message.text
        translation = translator.translate(text)
        buttons = [
            [InlineKeyboardButton("Hindi 🇮🇳", callback_data=f"hi|{text}"),
             InlineKeyboardButton("English 🇬🇧", callback_data=f"en|{text}")],
            [InlineKeyboardButton("Spanish 🇪🇸", callback_data=f"es|{text}"),
             InlineKeyboardButton("French 🇫🇷", callback_data=f"fr|{text}")]
        ]
        reply_markup = InlineKeyboardMarkup(buttons)
        update.message.reply_text(
            f"Detected language: {translation.src}\nDefault translation ({translation.dest}): {translation.text}",
            reply_markup=reply_markup
        )
    except Exception:
        update.message.reply_text("Error translating text. Try again!")

def translate_to(update: Update, context: CallbackContext):
    try:
        args = context.args
        if len(args) < 2:
            update.message.reply_text("Usage: /translate_to <language_code> <text>")
            return
        lang_code = args[0]
        text = " ".join(args[1:])
        translation = translator.translate(text, dest=lang_code)
        update.message.reply_text(f"Translated to {lang_code}:\n{translation.text}")
    except Exception:
        update.message.reply_text("Error translating text. Check language code.")

def button(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    data = query.data.split("|")
    lang_code = data[0]
    text = data[1]
    try:
        translation = translator.translate(text, dest=lang_code)
        query.edit_message_text(f"Translated to {lang_code}:\n{translation.text}")
    except Exception:
        query.edit_message_text("Error translating text.")

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("translate_to", translate_to))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, translate))
    dp.add_handler(CallbackQueryHandler(button))

    print("Advanced Google Translate Bot started...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()