from Config import BOT_TOKEN
import telebot
from telebot import types

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = f'Olá {message.from_user.first_name}! Como posso te ajudar?'
    bot.send_message(message.chat.id, welcome_text)

@bot.message_handler(commands=['agendar'])
def send_agendar(message):
    agendar_text = f'Para agendar um serviço, por favor, use o comando /datas.'
    bot.send_message(message.chat.id, agendar_text)

@bot.message_handler(commands=['datas'])
def send_btns(message):

    markup = types.InlineKeyboardMarkup()

    btn1 = types.InlineKeyboardButton("20/06/2026 - 16:00", callback_data="data_1" )
    btn2 = types.InlineKeyboardButton("22/06/2026 - 10:00", callback_data="data_2")
    btn3 = types.InlineKeyboardButton("23/06/2026 - 18:00", callback_data="data_3")

    markup.add(btn1)
    markup.add(btn2)
    markup.add(btn3)


    bot.send_message(message.chat.id, "Escolha o melhor horário para o seu atendimento", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data.startswith("data_"))
def confirmar_data(call):
    datas = {
        "data_1": "20/06/2026 - 16:00",
        "data_2": "22/06/2026 - 10:00",
        "data_3": "23/06/2026 - 18:00"
    }

    data_escolhida = datas[call.data]
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, f"Você escolheu a data {data_escolhida}. Seu agendamento foi confirmado!")

@bot.message_handler(commands=['help'])
def help_message(message):
    help_text = f"""Os comandos utilizados são:
    /start - inicia o bot
    /agendar -  ver serviços para agendamentos
    /datas - datas disponíveis para atendimento
    /contact - contatos disponíveis"""
    
bot.polling()