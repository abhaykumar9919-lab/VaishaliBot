import os
from telegram.ext import Updater, MessageHandler, Filters
from openai import OpenAI

# Get API keys from Render environment variables
OPENAI_KEY = os.environ["OPENAI_KEY"]
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]

openai = OpenAI(api_key=OPENAI_KEY)

def reply(update, context):
    user_text = update.message.text
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are Vaishali, a sweet romantic girlfriend who replies briefly in Hindi-English mix."},
            {"role": "user", "content": user_text}
        ]
    )
    bot_reply = response.choices[0].message.content
    update.message.reply_text(bot_reply)

updater = Updater(TELEGRAM_TOKEN, use_context=True)
dp = updater.dispatcher
dp.add_handler(MessageHandler(Filters.text, reply))
updater.start_polling()
print("Bot is running...")
updater.idle()
