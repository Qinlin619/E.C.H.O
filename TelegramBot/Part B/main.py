
import sys
import time
import telepot
from telepot.loop import MessageLoop
from telepot.namedtuple import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton 
from chat_gpt import response
from whisper import get_transcription
from file_handler import store_audio_file
from tts import text_to_speech

sys.path.append('../TelegramBot')
from settings import settings

TOKEN = settings['botToken']
bot = telepot.Bot(TOKEN)

test_reply = 'Wohoo, it works!!!'

def handle_msg(msg):

    content_type, chat_type, chat_id = telepot.glance(msg)      # Extract message data

    # The message in the chat is a text message
    if content_type == 'text':
        msg_content = msg['text'].strip()                       # Get message content and remove potential whitespaces on the sides

        if msg_content == 'Custom keyboard':                        
            send_custom_keyboard(chat_id)
        elif msg_content == 'Inline keyboard':                        
            send_inline_keyboard(chat_id)
        else:
            bot.sendMessage(chat_id, test_reply)


    # The message in the chat is voice message
    elif content_type == 'voice':
        # Save the voice message as "voice_message.ogg"
        file_name = "Part B/voice_message.ogg"
        store_audio_file(bot, msg, file_name)   # Use file_handler.py's store_audio_file function
        
        # Transcribe voice message to text
        transcription = get_transcription(file_name)    # Use whisper.py's get_transcription function
        print("Received message: " + transcription)

        # Generate response with ChatGPT
        print("Generating a response...")
        answer = response(transcription)    # Use chat_gpt.py's response function

        # Convert the response into speech
        print("Saving response as a voice file...")
        text_to_speech(answer)              # Use tts.py's text_to_speech function
        print("Audio saved as voice_response.mp3")

        # Send voice message in Telegram
        bot.sendVoice(chat_id, open("Part B/voice_response.mp3", "rb"))
        

# Generate and display a custom keyboard in the bot chat, triggered by sending "Custom keyboard"
def send_custom_keyboard(chat_id):
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='Send my contact', request_contact=True)], 
            [KeyboardButton(text='Send my location', request_location=True)],
            [KeyboardButton(text='🎉')]
        ],
        one_time_keyboard=True,
    )
    bot.sendMessage(chat_id, 'Press a button on the custom keyboard', reply_markup=keyboard) # Send custom keyboard


# Generate and display an inline keyboard in the bot chat, triggered by sending "Inline keyboard"
def send_inline_keyboard(chat_id):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text='A', callback_data='You chose option A'),
                InlineKeyboardButton(text='B', callback_data='You chose option B'),
            ],
        ],
    )
    bot.sendMessage(chat_id, 'Choose one of the following options', reply_markup=keyboard) # Send custom keyboard


# Function called by button press in Inline keyboard
def on_callback_query(msg):

    query_id, from_id, query_data = telepot.glance(msg, flavor='callback_query')

    #bot.answerCallbackQuery(query_id, text='Got it')       
    bot.sendMessage(from_id, query_data)


MessageLoop(bot, {'chat': handle_msg, 'callback_query': on_callback_query }).run_as_thread()

print('Listening...')
while True:
    time.sleep(5)

