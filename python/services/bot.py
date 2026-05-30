from telebot.async_telebot import AsyncTeleBot
from config import TELEGRAM_BOT_TOKEN

bot = AsyncTeleBot(TELEGRAM_BOT_TOKEN)







@bot.message_handler(func=lambda message: True)
async def echo(message):
    
    
    
    
    await bot.send_message(message.chat.id, message.text)









