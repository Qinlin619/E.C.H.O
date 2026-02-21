from pathlib import Path
from openai import OpenAI
import sys
sys.path.append('../TelegramBot')
from settings import settings
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
#go to the settings.py file and update your own token from openai
OPENAI_API_KEY = settings["openAIToken"]

client = OpenAI(api_key=OPENAI_API_KEY)

def text_to_speech(text, output="voice_response.mp3"):
  speech_file_path = Path(__file__).parent / output
  response = client.audio.speech.create(
    model="tts-1",
    voice="alloy",
    input=text
  )

  response.stream_to_file(speech_file_path)
