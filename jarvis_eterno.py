import telebot
import time

# CONFIGURAÇÕES DE ELITE DE ALEXANDRIA
TOKEN = '7721550019:AAFFPxnuY8mPiWskkWr0a7Yh5g_Oe8CDUmE'
SUSERANO_ID = '8603380397'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'oi'])
def welcome(message):
    bot.reply_to(message, "🏛️ JARVIS ONLINE NO 10G!\n\n🔱 Saudações, Suserano Scherer.\n🌀 O Império de Alexandria está seguro.\n附")

@bot.message_handler(commands=['saldo'])
def check_balance(message):
    bot.reply_to(message, "💰 SALDO ATUAL: 4.444,00 SZR\n📈 Status: Em Ascensão 10G")

print("[📡] JARVIS EM ESCUTA NO 10G... (MODO GITHUB ATIVO)")
bot.infinity_polling()
