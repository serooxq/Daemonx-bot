import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "7682953388:AAE1oVHyF6a3Wf0uS9sEZ8erW8b_9viK1h0"
bot = telebot.TeleBot(BOT_TOKEN)

EMOJI_FIRE = '<tg-emoji emoji-id="5465545609172033537">🔥</tg-emoji>'
EMOJI_LIGHTNING = '<tg-emoji emoji-id="5445284705574653243">⚡️</tg-emoji>'

@bot.message_handler(commands=['start'])
def start_command(message):
    welcome_text = (
        f"{EMOJI_LIGHTNING} <b>أهلاً بك في بوت فرقة الذئاب</b> {EMOJI_LIGHTNING}\n\n"
        "اضغط على الأزرار في الأسفل للتحكم"
    )
    
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("🔴 قسم الباند", callback_data="ban_section"),
        InlineKeyboardButton("🟢 قسم الهكر", callback_data="hack_section"),
        InlineKeyboardButton("🔴 مطور البوت", url="https://t.me/plxi0"), 
        InlineKeyboardButton("🟢 كروب الفرقة", url="https://t.me/+RrtzuNiZz7U5YTE6")
    )
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=keyboard, parse_mode="HTML")

@bot.callback_query_handler(func=lambda call: True)
def handle_buttons(call):
    if call.data == "ban_section":
        bot.answer_callback_query(call.id, "قسم الباند غير جاهز", show_alert=True)
    elif call.data == "hack_section":
        bot.answer_callback_query(call.id, "قسم الهكر غير جاهز", show_alert=True)

if __name__ == "__main__":
    print("البوت شغال")
    bot.infinity_polling()