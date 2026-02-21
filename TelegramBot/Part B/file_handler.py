import io
import requests
import sys
sys.path.append('../TelegramBot')
from settings import settings

TOKEN = settings['botToken']

def store_audio_file(bot, telegram_msg, file_name):
        # Download voice message
        file_id = telegram_msg['voice']['file_id']
        file_path = bot.getFile(file_id)['file_path']
        file_url = f"https://api.telegram.org/file/bot{TOKEN}/{file_path}"
        file_response = requests.get(file_url)
        audio_data = io.BytesIO(file_response.content)

        # Save the audio file temporarily
        with open(file_name, "wb") as f:
            f.write(audio_data.getbuffer())