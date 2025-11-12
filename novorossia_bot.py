
import telebot
from telebot import types

TOKEN = '8526399890:AAFnue4ofc6f791TbbDQquR7qUFaE-Fk63s'
bot = telebot.TeleBot(TOKEN)

quiz = [
    {
        'question': 'Что НЕ входит в состав Новороссии?',
        'options': ['Крым', 'ЛНР', 'ДНР'],
        'correct': 0  # Крым
    },
    {
        'question': 'Самая высокая точка Донецкой области?',
        'options': ['Саур Могила', 'Героям фашизма', 'Аллея героев'],
        'correct': 0  # Памятники
    },
    {
        'question': 'Круто! После чьих завоеваний появилась Новороссия?',
        'options': ['Екатерина II', 'Петр I', 'Рюрикович'],
        'correct': 0  # Екатерина II
    }
]

user_data = {}
user_progress = {}

PHOTOS = [
    {"file": "img/novoros3.png", "caption": "Факт 1: Новороссия создана в 1764 году по указу Екатерины II."},
    {"file": "img/novorossia1.jpg", "caption": "Факт 2: В состав Новороссии входили земли от Днестра до Дона."},
    {"file": "img/novorossia2.jpg", "caption": "Факт 3: Символ Новороссии — чёрно-сине-красный флаг."},
]

# Функция запуска викторины
def start_quiz(chat_id):
    user_data[chat_id] = {'score': 0, 'current': 0}  # Инициализация данных по пользователю
    send_question(chat_id)

# Отправляем вопрос викторины
def send_question(chat_id):
    idx = user_data[chat_id]['current']
    if idx < len(quiz):
        q = quiz[idx]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        for option in q['options']:
            markup.add(types.KeyboardButton(option))
        bot.send_message(chat_id, q['question'], reply_markup=markup)
    else:
        score = user_data[chat_id]['score']
        with open("img/sert.png", 'rb') as f:
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            btn_next = types.KeyboardButton("Дальше")
            markup.add(btn_next)

            bot.send_photo(chat_id, f, "img/sert.png", reply_markup=markup)
        bot.send_message(chat_id, f"Викторина завершена! Ваш результат: {score} из {len(quiz)},. Более подробно о Новороссии можете узнать на сайте: http://127.0.0.1:5000 ",
                         reply_markup=types.ReplyKeyboardRemove())
        user_data.pop(chat_id)  # Очистка данных после викторины

# Обработка ответа на викторину
@bot.message_handler(func=lambda message: message.chat.id in user_data)
def handle_quiz_answer(message):
    chat_id = message.chat.id
    idx = user_data[chat_id]['current']
    q = quiz[idx]

    try:
        selected = q['options'].index(message.text)
    except ValueError:
        bot.send_message(chat_id, "Пожалуйста, выберите вариант ответа с помощью кнопок.")
        return

    if selected == q['correct']:
        user_data[chat_id]['score'] += 1

    user_data[chat_id]['current'] += 1
    send_question(chat_id)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    btn_yes = types.KeyboardButton("Да")
    markup.add(btn_yes)

    welcome_text = "Привет!\nЯ — бот о Новороссии.\n\nХотите узнать больше?"
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)
    user_progress[message.chat.id] = 0

@bot.message_handler(func=lambda message: message.text == "Да")
def start_photos(message):
    send_next_photo(message.chat.id, 0)

@bot.message_handler(func=lambda message: message.text == "Дальше")
def next_photo_handler(message):
    chat_id = message.chat.id
    if chat_id not in user_progress:
        bot.reply_to(message, "Сначала напишите /start")
        return

    current_index = user_progress[chat_id]

    if current_index < len(PHOTOS) - 1:
        send_next_photo(chat_id, current_index + 1)
    else:
        bot.send_message(
            chat_id,
            "Отлично! Вы прошли все факты.\n\nТеперь проверим знания — будет викторина на 3 вопросов!",
            reply_markup=types.ReplyKeyboardRemove()
        )
        start_quiz(chat_id)  # Запускаем викторину после фактов

def send_next_photo(chat_id, index):
    photo_data = PHOTOS[index]
    try:
        with open(photo_data["file"], 'rb') as f:
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            btn_next = types.KeyboardButton("Дальше")
            markup.add(btn_next)

            bot.send_photo(chat_id, f, caption=photo_data["caption"], reply_markup=markup)
        user_progress[chat_id] = index
    except Exception as e:
        bot.send_message(chat_id, "Ошибка: не удалось загрузить фото.")

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()

