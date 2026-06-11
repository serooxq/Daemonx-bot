import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

BOT_TOKEN = "7682953388:AAE1oVHyF6a3Wf0uS9sEZ8erW8b_9viK1h0"
bot = telebot.TeleBot(BOT_TOKEN)

# الرابط الجديد المعدل لـ Daemonx-bot
WEB_APP_URL = "https://serooxq.github.io/Daemonx-bot/index.html"

@bot.message_handler(commands=['start'])
def start_command(message):
    welcome_text = "<b>⚡️ أهلاً بك في بوت فرقة الذئاب ⚡️</b>\n\nاضغط على الزر بالأسفل لفتح لوحة التحكم الملونة:"
    
    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton("🔥 فتح لوحة التحكم 🔥", web_app=WebAppInfo(url=WEB_APP_URL))
    )
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=keyboard, parse_mode="HTML")

if __name__ == "__main__":
    print("البوت شغال")
    bot.infinity_polling()
