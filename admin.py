
import telebot
import time

TOKEN = '7485399765:AAG564qzF67EgJgFx5loHD37WcCpz5-h9xA'
bot = telebot.TeleBot(TOKEN)

admin_id = 1656702925  # ID группы или канала

user_allowed = {}
user_last_message_time = {}
SPAM_INTERVAL = 1  # секунд между сообщениями

def get_keyboard():
    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("Написать администратору")
    keyboard.row("Остановить пересылку")
    return keyboard

@bot.message_handler(commands=['start'])
def start(message):
    user_allowed[message.from_user.id] = False
    bot.send_message(message.chat.id, "Добро пожаловать! Выберите действие:", reply_markup=get_keyboard())

@bot.message_handler(commands=['write_admin'])
def enable_forwarding(message):
    user_allowed[message.from_user.id] = True
    bot.send_message(message.chat.id, "Пересылка сообщений администратору включена.", reply_markup=get_keyboard())

@bot.message_handler(commands=['stop_forward'])
def disable_forwarding(message):
    user_allowed[message.from_user.id] = False
    bot.send_message(message.chat.id, "Пересылка сообщений остановлена.", reply_markup=get_keyboard())

@bot.message_handler(func=lambda m: m.text == "Написать администратору")
def write_admin_button(message):
    user_allowed[message.from_user.id] = True
    bot.send_message(message.chat.id, "Теперь ваши сообщения будут пересылаться администратору.", reply_markup=get_keyboard())

@bot.message_handler(func=lambda m: m.text == "Остановить пересылку")
def stop_forwarding_button(message):
    user_allowed[message.from_user.id] = False
    bot.send_message(message.chat.id, "Пересылка сообщений остановлена.", reply_markup=get_keyboard())

@bot.message_handler(func=lambda message: True)
def forward_to_admin(message):
    user_id = message.from_user.id
    if user_allowed.get(user_id):
        current_time = time.time()
        last_time = user_last_message_time.get(user_id, 0)

        if current_time - last_time < SPAM_INTERVAL:
            bot.send_message(message.chat.id, f"Пожалуйста, не отправляйте сообщения чаще, чем раз в 2 часа")
            return

        user_last_message_time[user_id] = current_time
        try:
            bot.forward_message(admin_id, message.chat.id, message.message_id)
        except Exception:
            bot.send_message(message.chat.id, "Ошибка при пересылке сообщения администратору.")
    else:
        bot.send_message(message.chat.id, "Пересылка отключена. Чтобы включить, нажмите кнопку или введите /write_admin.")

bot.polling(none_stop=True)
