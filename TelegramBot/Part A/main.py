import sys
import time
import telepot
from telepot.loop import MessageLoop
from telepot.namedtuple import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton 

sys.path.append('../TelegramBot')
from settings import settings

TOKEN = settings['botToken']
bot = telepot.Bot(TOKEN)

def handle_msg(msg):
	# Extract message data
    content_type, chat_type, chat_id = telepot.glance(msg)      

    text = 'Wohoo it works!!!'
    bot.sendMessage(chat_id, text)  # Send message


# Function called by button press in Inline keyboard
def on_callback_query(msg):
    query_id, from_id, query_data = telepot.glance(msg, flavor='callback_query')
    #bot.answerCallbackQuery(query_id, text='Got it')       
    bot.sendMessage(from_id, query_data)

MessageLoop(bot, {'chat': handle_msg, 'callback_query': on_callback_query }).run_as_thread()

print('Listening...')

while True:
    time.sleep(10)