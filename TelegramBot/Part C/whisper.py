from openai import OpenAI
import sys
sys.path.append('../TelegramBot')
from settings import settings

#go to the settings.py file and update your own token from openai
OPENAI_API_KEY = settings["openAIToken"]

client = OpenAI(api_key=OPENAI_API_KEY)

def get_transcription(file_path): 
    transcription = client.audio.transcriptions.create(
        model="whisper-1", 
        file=open(file_path, "rb")
    )

    return transcription.text
