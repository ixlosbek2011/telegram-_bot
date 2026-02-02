import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler

# Log qilish
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Conversation holatlari
NAME, PHONE, EMAIL = range(3)


# Start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"Assalomu alaykum {user.first_name}!\n"
        "Botimizga xush kelibsiz!\n"
        "Ro'yxatdan o'tish uchun /register komandasini yuboring."
    )

# Ro'yxatdan o'tishni boshlash
async def register(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ismingizni kiriting:")
    return NAME

# Ism qabul qilish
async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['name'] = update.message.text
    await update.message.reply_text("Telefon raqamingizni kiriting:")
    return PHONE

# Telefon raqam qabul qilish
async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['phone'] = update.message.text
    await update.message.reply_text("Email manzilingizni kiriting:")
    return EMAIL

# Email qabul qilish va yakunlash
async def get_email(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['email'] = update.message.text
    
    # Ma'lumotlarni jamlash
    user_info = (
        f"✅ Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!\n\n"
        f"👤 Ism: {context.user_data['name']}\n"
        f"📞 Telefon: {context.user_data['phone']}\n"
        f"📧 Email: {context.user_data['email']}\n\n"
        f"Ma'lumotlaringiz saqlandi!"
    )
    
    await update.message.reply_text(user_info)
    
    # Ma'lumotlarni faylga saqlash (ixtiyoriy)
    with open('users.txt', 'a') as f:
        f.write(f"{context.user_data['name']}, {context.user_data['phone']}, {context.user_data['email']}\n")
    
    return ConversationHandler.END

# Bekor qilish
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Ro'yxatdan o'tish bekor qilindi.")
    return ConversationHandler.END

# Asosiy funksiya
def main():
    # Bot tokenini o'zingizning token bilan almashtiring
    TOKEN = ""
    
    # Application yaratish
    application = Application.builder().token(TOKEN).build()
    
    # Conversation handler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('register', register)],
        states={
            NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_phone)],
            EMAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_email)],
        },
        fallbacks=[CommandHandler('cancel', cancel)]
    )
    
    # Handlerni qo'shish
    application.add_handler(CommandHandler("start", start))
    application.add_handler(conv_handler)
    
    # Botni ishga tushurish
    application.run_polling()

if __name__ == '__main__':
    main()