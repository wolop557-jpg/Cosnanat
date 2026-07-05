import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# توکن ربات خودت را داخل کوتیشن قرار بده
API_TOKEN = '8769261567:AAG7y8iMo8xzkYnIGpzkHspR9kXxTjVGNhI'

bot = telebot.TeleBot(API_TOKEN)

# پاسخ به دستور استارت
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "ربات مدیریت گروه روشن است و آماده کار می‌باشد!")

# ساخت دکمه شیشه‌ای اخراج برای پیام‌های سنجاق شده یا خوش‌آمدگویی
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    # این یک نمونه دکمه اخراج است
    markup = InlineKeyboardMarkup()
    markup.row_width = 1
    markup.add(InlineKeyboardButton("اخراج کاربر (فقط ادمین)", callback_data="kick_user"))
    
    if "اخراج" in message.text:
        bot.send_message(message.chat.id, "برای اخراج روی دکمه زیر بزنید:", reply_markup=markup)

# عملیات کلیک روی دکمه اخراج
@bot.callback_query_handler(func=lambda call: call.data == "kick_user")
def callback_query(call):
    # بررسی ادمین بودن شخص کلیک‌کننده
    chat_member = bot.get_chat_member(call.message.chat.id, call.from_user.id)
    if chat_member.status in ['creator', 'administrator']:
        if call.message.reply_to_message:
            user_id_to_kick = call.message.reply_to_message.from_user.id
            bot.ban_chat_member(call.message.chat.id, user_id_to_kick)
            bot.answer_callback_query(call.id, "کاربر با موفقیت اخراج شد.")
        else:
            bot.answer_callback_query(call.id, "این پیام ریپلای نشده است!")
    else:
        bot.answer_callback_query(call.id, "شما ادمین نیستید!", show_alert=True)

# روشن نگه داشتن ربات
bot.infinity_polling()
  
