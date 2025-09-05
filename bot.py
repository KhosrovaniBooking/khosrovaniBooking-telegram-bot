from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

import os
TOKEN = os.environ.get("TOKEN")


# دکمه‌ها
def main_menu():
    keyboard = [
        [InlineKeyboardButton("رزرو نوبت", callback_data='reserve')],
        [InlineKeyboardButton("اطلاع‌رسانی خودکار", callback_data='notify')],
        [InlineKeyboardButton("تماس با ما", callback_data='contact')]
    ]
    return InlineKeyboardMarkup(keyboard)

# شروع
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! به ربات ما خوش آمدید.", reply_markup=main_menu())

# پاسخ به دکمه‌ها
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "reserve":
        await query.edit_message_text(text="برای رزرو نوبت، لطفاً شماره تماس و تاریخ را ارسال کنید.")
    elif query.data == "notify":
        await query.edit_message_text(text="شما در لیست اطلاع‌رسانی خودکار قرار گرفتید.")
    elif query.data == "contact":
        await query.edit_message_text(text="برای تماس با ما: example@example.com")

# راه‌اندازی ربات
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))

print("ربات شما آماده است...")
app.run_polling()
