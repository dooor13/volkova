import telebot
from config import API_KEY

bot = telebot.TeleBot(API_KEY)

@bot.message_handler(commands = ["start"])
def start(message):
    bot.send_message(message.chat.id, "Hello World")

@bot.message_handler(commands = ['help'])

def help(message):
    bot.send_message(message.chat.id, "\n start - запуск бота. \n help -выводит список команд и их функции")

@bot.message_handler(commands = ['about'])

def about(message):
    bot.send_massage(message.chat.id, text = "Этот бот создан ")

bot.polling()