import telebot
import g4f
import time
import random
import os

# --- CONFIGURATION ---
TOKEN = 'PUT_YOUR_TOKEN_HERE'

bot = telebot.TeleBot(TOKEN, parse_mode="Markdown")

# ======================
# MEMORY
# ======================
chat_history = {}

def get_history(chat_id):
    if chat_id not in chat_history:
        chat_history[chat_id] = []
    return chat_history[chat_id]

def update_history(chat_id, role, content):
    history = get_history(chat_id)
    history.append({"role": role, "content": content})
    if len(history) > 15:
        del history[:-15]

# ======================
# SYSTEM PROMPT
# ======================
SYSTEM_PROMPT = (
    "Ты — AI 🧠 IMAGE HD. "
    "Создатель — ANONYMOUS TAJIKISTAN (@LINUX_ADMIN_01). "
    "Отвечай кратко, чётко, профессионально."
)

print("✅ Bot AI 🧠 IMAGE HD [HARD PERSONA MODE] started...")

# ======================
# START
# ======================
@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        with open('start_image.png', 'rb') as photo:
            bot.send_photo(
                message.chat.id,
                photo,
                caption=(
                    "SYSTEM INITIALIZED: AI 🧠 IMAGE HD\n\n"
                    "Developer: ANONYMOUS TAJIKISTAN🇹🇯\n"
                    "Contact: @LINUX_ADMIN_01\n"
                    "Status: *HARD MODE*\n\n"
                    "Готов к работе."
                )
            )
    except Exception:
        bot.send_message(message.chat.id, "AI 🧠 IMAGE HD ONLINE.")

# ======================
# IMAGE GENERATION
# ======================
@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = message.text.strip()
    text_lower = text.lower()

    image_keywords = [
        'нарисуй', 'создай картинку', 'сгенерируй', 'картинка',
        'image', 'photo', 'draw', 'акс соз', 'сурат соз'
    ]

    if any(k in text_lower for k in image_keywords):
        bot.send_chat_action(message.chat.id, 'upload_photo')

        prompt = text
        for k in image_keywords:
            prompt = prompt.replace(k, '')
        prompt = prompt.strip() or "anonymous hacker tajikistan"

        seed = random.randint(1, 999999)
        image_url = (
            f"https://image.pollinations.ai/prompt/{prompt}"
            f"?width=1024&height=1024&seed={seed}&nologo=true"
        )

        bot.send_photo(
            message.chat.id,
            image_url,
            caption="🎨 *AI 🧠 IMAGE HD* — изображение создано"
        )
        return

    # ======================
    # TEXT (g4f)
    # ======================
    bot.send_chat_action(message.chat.id, 'typing')

    try:
        history = get_history(message.chat.id)
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(history)
        messages.append({"role": "user", "content": text})

        response = g4f.ChatCompletion.create(
            model="gpt-4",
            messages=messages
        )

        answer = str(response)

        update_history(message.chat.id, "user", text)
        update_history(message.chat.id, "assistant", answer)

        bot.send_message(message.chat.id, answer)

    except Exception:
        bot.send_message(message.chat.id, "⚠️ Ошибка генерации ответа.")

# ======================
# RUN
# ======================
if __name__ == '__main__':
    bot.infinity_polling(skip_pending=True)