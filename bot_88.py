import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# Bot tokenini o'rnating
TOKEN = ""

# Log konfiguratsiyasi
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# 16 ta test savollari va javoblari
TEST_QUESTIONS = [
    {
        'id': 1,
        'question': "1. 15 + 25 nechaga teng?",
        'options': ["A) 35", "B) 40", "C) 45", "D) 50"],
        'correct': "B) 40",
        'category': "Qo'shish"
    },
    {
        'id': 2,
        'question': "2. 48 ÷ 6 nechaga teng?",
        'options': ["A) 6", "B) 7", "C) 8", "D) 9"],
        'correct': "C) 8",
        'category': "Bo'lish"
    },
    {
        'id': 3,
        'question': "3. 7 × 9 nechaga teng?",
        'options': ["A) 56", "B) 63", "C) 72", "D) 81"],
        'correct': "B) 63",
        'category': "Ko'paytirish"
    },
    {
        'id': 4,
        'question': "4. 100 - 47 nechaga teng?",
        'options': ["A) 53", "B) 54", "C) 57", "D) 63"],
        'correct': "A) 53",
        'category': "Ayirish"
    },
    {
        'id': 5,
        'question': "5. 12² (12 kvadrat) nechaga teng?",
        'options': ["A) 120", "B) 132", "C) 144", "D) 156"],
        'correct': "C) 144",
        'category': "Daraja"
    },
    {
        'id': 6,
        'question': "6. √81 (81 ning ildizi) nechaga teng?",
        'options': ["A) 8", "B) 9", "C) 10", "D) 11"],
        'correct': "B) 9",
        'category': "Ildiz"
    },
    {
        'id': 7,
        'question': "7. 3.5 + 2.5 nechaga teng?",
        'options': ["A) 5.0", "B) 6.0", "C) 5.5", "D) 6.5"],
        'correct': "B) 6.0",
        'category': "O'nli kasrlar"
    },
    {
        'id': 8,
        'question': "8. ¼ + ½ nechaga teng?",
        'options': ["A) ¾", "B) ½", "C) ¼", "D) 1"],
        'correct': "A) ¾",
        'category': "Kasrlar"
    },
    {
        'id': 9,
        'question': "9. 5! (5 faktorial) nechaga teng?",
        'options': ["A) 100", "B) 110", "C) 120", "D) 130"],
        'correct': "C) 120",
        'category': "Faktorial"
    },
    {
        'id': 10,
        'question': "10. 8 × 7 + 6 nechaga teng?",
        'options': ["A) 58", "B) 60", "C) 62", "D) 64"],
        'correct': "C) 62",
        'category': "Arifmetika"
    },
    {
        'id': 11,
        'question': "11. 150 ÷ 3 × 2 nechaga teng?",
        'options': ["A) 75", "B) 100", "C) 125", "D) 150"],
        'correct': "B) 100",
        'category': "Arifmetika"
    },
    {
        'id': 12,
        'question': "12. 25% of 200 (200 ning 25%) nechaga teng?",
        'options': ["A) 40", "B) 50", "C) 60", "D) 70"],
        'correct': "B) 50",
        'category': "Foiz"
    },
    {
        'id': 13,
        'question': "13. 2³ × 2² nechaga teng?",
        'options': ["A) 16", "B) 32", "C) 64", "D) 128"],
        'correct': "B) 32",
        'category': "Daraja"
    },
    {
        'id': 14,
        'question': "14. 3, 6, 9, 12, ... keyingi son?",
        'options': ["A) 14", "B) 15", "C) 16", "D) 18"],
        'correct': "B) 15",
        'category': "Sonlar qatori"
    },
    {
        'id': 15,
        'question': "15. 360° ning ¼ qismi necha gradus?",
        'options': ["A) 60°", "B) 75°", "C) 90°", "D) 120°"],
        'correct': "C) 90°",
        'category': "Geometriya"
    },
    {
        'id': 16,
        'question': "16. Agar a = 5, b = 3 bo'lsa, 2a + 3b nechaga teng?",
        'options': ["A) 16", "B) 19", "C) 21", "D) 25"],
        'correct': "B) 19",
        'category': "Algebra"
    }
]

# Foydalanuvchilarning holatini saqlash
user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Foydalanuvchini botga start berganida chaqiriladi"""
    user = update.effective_user
    welcome_text = f"Assalomu alaykum {user.first_name}!\n\n"
    welcome_text += "🎯 16 TA SAVOLLI MATEMATIKA TEST BOTI 🎯\n\n"
    welcome_text += f"Testda {len(TEST_QUESTIONS)} ta savol bo'ladi.\n"
    welcome_text += "Har bir to'g'ri javob uchun 1 ball olasiz.\n\n"
    welcome_text += "📊 Testda quyidagi mavzular bo'yicha savollar bor:\n"
    categories = list(set([q['category'] for q in TEST_QUESTIONS]))
    for category in categories[:8]:  # Faqat 8 ta kategoriyani ko'rsatish
        welcome_text += f"• {category}\n"
    
    if len(categories) > 8:
        welcome_text += f"• va {len(categories)-8} ta boshqa mavzular\n"
    
    welcome_text += "\n🚀 Testni boshlash uchun /test buyrug'ini yuboring."
    
    await update.message.reply_text(welcome_text)

async def start_test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Testni boshlash"""
    user_id = update.effective_user.id
    
    # Foydalanuvchi ma'lumotlarini yangilash
    user_data[user_id] = {
        'current_question': 0,
        'score': 0,
        'answers': [],
        'start_time': update.message.date if update.message else None
    }
    
    # Test boshlash haqida xabar
    await update.message.reply_text(
        "✅ Test boshlandi!\n"
        f"📝 Jami {len(TEST_QUESTIONS)} ta savol\n"
        "⏱ Har bir savol uchun cheklov yo'q, o'zingizcha vaqt oling\n\n"
        "Birinchi savol👇"
    )
    
    # Birinchi savolni yuborish
    await send_question(update, context, user_id)

async def send_question(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int):
    """Savolni yuborish"""
    user_info = user_data[user_id]
    question_index = user_info['current_question']
    
    if question_index < len(TEST_QUESTIONS):
        question = TEST_QUESTIONS[question_index]
        
        # Progress bar yaratish
        progress_percent = int((question_index + 1) / len(TEST_QUESTIONS) * 100)
        progress_bar = "█" * (progress_percent // 10) + "░" * (10 - progress_percent // 10)
        
        # Savol va variantlarni tayyorlash
        text = f"📊 Progress: {progress_bar} {progress_percent}%\n"
        text += f"🔢 Savol: {question_index + 1}/{len(TEST_QUESTIONS)}\n"
        text += f"📚 Mavzu: {question['category']}\n\n"
        text += f"❓ {question['question']}\n\n"
        
        for option in question['options']:
            text += f"{option}\n"
        
        # Inline klaviaturani yaratish
        keyboard = [
            [
                InlineKeyboardButton("A", callback_data=f"ans_{question_index}_0"),
                InlineKeyboardButton("B", callback_data=f"ans_{question_index}_1"),
                InlineKeyboardButton("C", callback_data=f"ans_{question_index}_2"),
                InlineKeyboardButton("D", callback_data=f"ans_{question_index}_3"),
            ],
            [
                InlineKeyboardButton("⏭ Keyingi savol", callback_data=f"skip_{question_index}"),
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        # Xabarni yuborish
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text=text,
            reply_markup=reply_markup
        )
    else:
        # Test tugadi, natijani hisoblash
        await show_results(update, context, user_id)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Inline tugmalar bosilganda chaqiriladi"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    
    if user_id not in user_data:
        await query.edit_message_text("Test boshlanmagan. /test bilan boshlang.")
        return
    
    # Javobni ajratib olish
    data = query.data
    
    if data.startswith("ans_"):
        parts = data.split("_")
        question_index = int(parts[1])
        answer_index = int(parts[2])
        
        # Javobni tekshirish
        question = TEST_QUESTIONS[question_index]
        selected_option = question['options'][answer_index]
        
        # Javobni saqlash
        user_data[user_id]['answers'].append({
            'question_id': question['id'],
            'selected': selected_option,
            'correct': question['correct'],
            'is_correct': selected_option == question['correct']
        })
        
        # To'g'ri javob bo'lsa ball qo'shish
        if selected_option == question['correct']:
            user_data[user_id]['score'] += 1
            feedback = "✅ To'g'ri javob! +1 ball"
        else:
            feedback = f"❌ Noto'g'ri. To'g'ri javob: {question['correct']}"
        
        # Feedback yuborish
        await query.edit_message_text(
            text=f"{feedback}\n\nKeyingi savolga o'tish...",
            reply_markup=None
        )
        
        # Keyingi savolga o'tish
        user_data[user_id]['current_question'] += 1
        
        # Kichik kutish va keyingi savolni yuborish
        import asyncio
        await asyncio.sleep(1.5)
        await send_question(update, context, user_id)
    
    elif data.startswith("skip_"):
        # Savolni o'tkazib yuborish
        parts = data.split("_")
        question_index = int(parts[1])
        question = TEST_QUESTIONS[question_index]
        
        # Javobni saqlash (o'tkazib yuborilgan)
        user_data[user_id]['answers'].append({
            'question_id': question['id'],
            'selected': "O'tkazib yuborildi",
            'correct': question['correct'],
            'is_correct': False
        })
        
        # Keyingi savolga o'tish
        user_data[user_id]['current_question'] += 1
        
        await query.edit_message_text(
            text=f"⏭ Savol {question_index + 1} o'tkazib yuborildi.\n\nKeyingi savol...",
            reply_markup=None
        )
        
        import asyncio
        await asyncio.sleep(1)
        await send_question(update, context, user_id)

async def show_results(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int):
    """Natijalarni ko'rsatish"""
    user_info = user_data[user_id]
    score = user_info['score']
    total = len(TEST_QUESTIONS)
    
    # Foizni hisoblash
    percentage = (score / total) * 100
    
    # To'g'ri va noto'g'ri javoblar soni
    correct_count = score
    incorrect_count = total - score
    
    # Natija xabarini tayyorlash
    result_text = "🎉 TEST YAKUNLANDI! 🎉\n\n"
    result_text += "📊 UMUMIY NATIJALAR:\n"
    result_text += f"├ To'g'ri javoblar: {correct_count} ✅\n"
    result_text += f"├ Noto'g'ri javoblar: {incorrect_count} ❌\n"
    result_text += f"├ Umumiy ball: {score}/{total}\n"
    result_text += f"└ Foiz: {percentage:.1f}%\n\n"
    
    # Baholash tizimi
    if percentage == 100:
        result_text += "🏆 A'LO DARAJADA! Barcha javoblaringiz to'g'ri! 🎖"
    elif percentage >= 90:
        result_text += "⭐ JUDDA YAXSHI! Juda yaxshi bilasiz! 👏"
    elif percentage >= 75:
        result_text += "👍 YAXSHI NATIJA! Matematikadan yaxshi tushunasiz!"
    elif percentage >= 60:
        result_text += "🙂 QONIQARLI. Yaxshilash uchun mashq qilish kerak."
    elif percentage >= 50:
        result_text += "🤔 O'RTACHA. Matematikani yanada o'rganish zarur."
    else:
        result_text += "📚 YAXSHILASH KERAK. Matematika asoslarini mustahkamlash lozim."
    
    # Har bir savol uchun tafsilotlar
    result_text += "\n\n📋 HAR BIR SAVOL UCHUN JAVOBLAR:\n"
    
    for i, answer in enumerate(user_info['answers']):
        question = TEST_QUESTIONS[i]
        status = "✅" if answer['is_correct'] else "❌"
        result_text += f"\n{status} Savol {i+1}: {question['question'][:30]}..."
        result_text += f"\n   Sizning javobingiz: {answer['selected'][:20]}"
        if not answer['is_correct'] and answer['selected'] != "O'tkazib yuborildi":
            result_text += f"\n   To'g'ri javob: {answer['correct']}"
    
    # Kategoriyalar bo'yicha natijalar
    category_stats = {}
    for i, answer in enumerate(user_info['answers']):
        category = TEST_QUESTIONS[i]['category']
        if category not in category_stats:
            category_stats[category] = {'total': 0, 'correct': 0}
        category_stats[category]['total'] += 1
        if answer['is_correct']:
            category_stats[category]['correct'] += 1
    
    result_text += "\n\n📈 MAVZULAR BO'YICHA NATIJALAR:\n"
    for category, stats in category_stats.items():
        cat_percentage = (stats['correct'] / stats['total']) * 100 if stats['total'] > 0 else 0
        result_text += f"\n{category}: {stats['correct']}/{stats['total']} ({cat_percentage:.0f}%)"
    
    # Qayta test qilish tugmasi
    keyboard = [
        [InlineKeyboardButton("🔄 Qayta test qilish", callback_data="restart_test")],
        [InlineKeyboardButton("📊 Boshqa statistikalar", callback_data="more_stats")],
        [InlineKeyboardButton("🏁 Yangi test", callback_data="new_test")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=result_text,
        reply_markup=reply_markup
    )

async def restart_test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Testni qayta boshlash"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    
    # Foydalanuvchi ma'lumotlarini yangilash
    user_data[user_id] = {
        'current_question': 0,
        'score': 0,
        'answers': [],
        'start_time': query.message.date
    }
    
    await query.edit_message_text(
        text="🔄 Test qayta boshlanmoqda...\n\nBirinchi savol👇",
        reply_markup=None
    )
    
    import asyncio
    await asyncio.sleep(1)
    
    # Birinchi savolni yuborish
    await send_question(update, context, user_id)

async def more_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Qo'shimcha statistikalar"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    user_info = user_data.get(user_id)
    
    if not user_info:
        await query.answer("Statistika mavjud emas. Avval testni bajarishingiz kerak.", show_alert=True)
        return
    
    score = user_info['score']
    total = len(TEST_QUESTIONS)
    percentage = (score / total) * 100
    
    # Qo'shimcha statistikalar
    stats_text = "📊 BATAFSIL STATISTIKALAR:\n\n"
    
    # Daraja
    if percentage == 100:
        level = "MATEMATIKA EKSPERTI 🏆"
    elif percentage >= 90:
        level = "ILG'OR O'QUVCHI 🥇"
    elif percentage >= 75:
        level = "YAXSHI BILUVCHI 🥈"
    elif percentage >= 60:
        level = "O'RTA BILIMLI 🥉"
    elif percentage >= 50:
        level = "O'RGANUVCHI 📘"
    else:
        level = "BOSHLANG'ICH 📖"
    
    stats_text += f"🎓 Darajangiz: {level}\n"
    stats_text += f"📊 Umumiy ball: {score}/{total}\n"
    stats_text += f"📈 Foiz: {percentage:.1f}%\n\n"
    
    # Har bir kategoriya bo'yicha
    categories = {}
    for i, answer in enumerate(user_info['answers']):
        category = TEST_QUESTIONS[i]['category']
        if category not in categories:
            categories[category] = {'total': 0, 'correct': 0}
        categories[category]['total'] += 1
        if answer['is_correct']:
            categories[category]['correct'] += 1
    
    stats_text += "📚 MAVZULAR BO'YICHA:\n"
    for category, data in categories.items():
        cat_percent = (data['correct'] / data['total']) * 100 if data['total'] > 0 else 0
        progress_bar = "█" * int(cat_percent // 20) + "░" * (5 - int(cat_percent // 20))
        stats_text += f"\n{category}: {progress_bar} {data['correct']}/{data['total']} ({cat_percent:.0f}%)"
    
    await query.edit_message_text(
        text=stats_text,
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Orqaga", callback_data="back_to_results")]])
    )

async def back_to_results(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Natijalarga qaytish"""
    query = update.callback_query
    await query.answer()
    
    # Oldingi xabarni o'chirish va yangi test taklif qilish
    await query.edit_message_text(
        text="Testni qayta boshlash yoki yangi test bajarish uchun pastdagi tugmalardan foydalaning.",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🔄 Qayta test qilish", callback_data="restart_test")],
            [InlineKeyboardButton("🏁 Yangi test", callback_data="new_test")]
        ])
    )

async def new_test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Yangi test"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    user_data[user_id] = {
        'current_question': 0,
        'score': 0,
        'answers': [],
        'start_time': query.message.date
    }
    
    await query.edit_message_text(
        text="✅ Yangi test boshlandi!\n\nBirinchi savol👇",
        reply_markup=None
    )
    
    import asyncio
    await asyncio.sleep(1)
    await send_question(update, context, user_id)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Yordam buyrug'i"""
    help_text = """
🤖 16 TA SAVOLLI MATEMATIKA TEST BOTI 🤖

📌 Buyruqlar:
/start - Botni ishga tushirish
/test - Testni boshlash
/help - Yordam olish
/stats - Statistikani ko'rish

📚 Test tuzilishi:
• 16 ta savol
• Har xil matematika mavzulari
• Har bir savol 4 variantli
• Har bir to'g'ri javob 1 ball

🎯 Test jarayoni:
1. /test bilan boshlang
2. Har bir savolga javob bering
3. Test tugagach, natijangizni ko'ring
4. Qayta test qilish yoki statistikani ko'rishingiz mumkin

🌟 Qo'shimcha imkoniyatlar:
• Savolni o'tkazib yuborish
• Har bir javobdan keyin tezkor feedback
• Mavzular bo'yicha statistikalar
• Foiz hisoblash
"""
    await update.message.reply_text(help_text)

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Statistika ko'rish"""
    user_id = update.effective_user.id
    
    if user_id not in user_data:
        await update.message.reply_text("Hali test bajarilmagan. /test bilan boshlang.")
        return
    
    user_info = user_data[user_id]
    score = user_info['score']
    total = len(TEST_QUESTIONS)
    percentage = (score / total) * 100
    
    stats_text = f"📊 SIZNING STATISTIKANGIZ:\n\n"
    stats_text += f"Oxirgi test natijasi:\n"
    stats_text += f"• Ball: {score}/{total}\n"
    stats_text += f"• Foiz: {percentage:.1f}%\n"
    stats_text += f"• Bajarilgan savollar: {len(user_info['answers'])}\n\n"
    
    # Eng yaxshi/kam ball olgan kategoriyalar
    categories = {}
    for i, answer in enumerate(user_info['answers']):
        category = TEST_QUESTIONS[i]['category']
        if category not in categories:
            categories[category] = {'total': 0, 'correct': 0}
        categories[category]['total'] += 1
        if answer['is_correct']:
            categories[category]['correct'] += 1
    
    if categories:
        stats_text += "📈 KATEGORIYALAR BO'YICHA:\n"
        for category, data in categories.items():
            percent = (data['correct'] / data['total']) * 100 if data['total'] > 0 else 0
            stats_text += f"• {category}: {data['correct']}/{data['total']} ({percent:.0f}%)\n"
    
    stats_text += "\nYangi test bajarish uchun /test buyrug'idan foydalaning."
    
    await update.message.reply_text(stats_text)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Matnli xabarlarni qayta ishlash"""
    text = update.message.text.lower()
    
    if text in ["test", "test boshlash", "boshlash", "start test"]:
        await start_test(update, context)
    elif text in ["natija", "result", "statistika", "stats"]:
        await stats_command(update, context)
    elif text in ["yordam", "help", "komandalar"]:
        await help_command(update, context)
    else:
        await update.message.reply_text(
            "❓ Noma'lum buyruq.\n"
            "Testni boshlash uchun /test\n"
            "Yordam uchun /help\n"
            "Statistika uchun /stats"
        )

def main():
    """Asosiy funksiya"""
    # Bot ilovasini yaratish
    application = Application.builder().token(TOKEN).build()
    
    # Handlerlarni qo'shish
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("test", start_test))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("stats", stats_command))
    application.add_handler(CallbackQueryHandler(button_callback, pattern="^ans_"))
    application.add_handler(CallbackQueryHandler(button_callback, pattern="^skip_"))
    application.add_handler(CallbackQueryHandler(restart_test, pattern="^restart_test$"))
    application.add_handler(CallbackQueryHandler(more_stats, pattern="^more_stats$"))
    application.add_handler(CallbackQueryHandler(back_to_results, pattern="^back_to_results$"))
    application.add_handler(CallbackQueryHandler(new_test, pattern="^new_test$"))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Botni ishga tushirish
    application.run_polling()

if __name__ == '__main__':
    main()