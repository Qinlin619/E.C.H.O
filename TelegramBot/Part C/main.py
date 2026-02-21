import sys
import time
import telepot
import random
import string
from pathlib import Path
from telepot.loop import MessageLoop
from telepot.namedtuple import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton 
from chat_gpt import response
from whisper import get_transcription
from file_handler import store_audio_file
from tts import text_to_speech
from dall_e import generate_image
from p5_connector import start_connector, new_story

sys.path.append('../TelegramBot')
from settings import settings

TOKEN = settings['botToken']
bot = telepot.Bot(TOKEN)

test_reply = 'Wohoo, it works!!!'

def handle_msg(msg):

    content_type, chat_type, chat_id = telepot.glance(msg)      # Extract message data

    # The message in the chat is a text message
    if content_type == 'text':
        bot.sendMessage(chat_id, test_reply)

    # Step 1: The message in the chat is voice message
    if content_type == 'voice':

        # Save the voice message
        file_name = "Part C/voice_message.ogg"
        store_audio_file(bot, msg, file_name)
        
        # Step 2: Transcribe voice message to text
        transcription = get_transcription(file_name)
        print("Received message: " + transcription)

        # Step 3: Generate response with ChatGPT
        print("Generating a response...")
        answer = response(transcription)

        story_id = ''.join(random.choices(string.ascii_lowercase, k=6)) # Create a string of 6 random letters

        # Step 4.a:  Convert the response into speech
        print("Saving response as a voice file...")
        audio_file_output = f"./p5/story/{story_id}-audio.mp3"
        text_to_speech(answer, audio_file_output)
        print(f"Audio saved as {audio_file_output}")

        # Step 4.b: Create an image for the message
        print("Generating image...")
        image_output = f"./p5/story/{story_id}-image.jpg"
        # Here we use a custom prompt
        generate_image(f"Generate an image without text for the following story: {answer}", image_output)
        print(f"Image saved as {image_output}")

        # Step 5: Send command to p5 to load a new story
        new_story(story_id)

        # Step 5.a (extra): Send voice message and image in Telegram
        parent_path = Path(__file__).parent
        bot.sendVoice(chat_id, open(parent_path / audio_file_output, "rb"))
        bot.sendPhoto(chat_id, open(parent_path / image_output, "rb"))

        
        


# Function called by button press in Inline keyboard
def on_callback_query(msg):

    query_id, from_id, query_data = telepot.glance(msg, flavor='callback_query')

    #bot.answerCallbackQuery(query_id, text='Got it')       
    bot.sendMessage(from_id, query_data)


MessageLoop(bot, {'chat': handle_msg, 'callback_query': on_callback_query }).run_as_thread()
print('Listening...')

# Start the p5 connector
start_connector()


