import sys
import requests
from pathlib import Path
from openai import OpenAI

sys.path.append('../TelegramBot')
from settings import settings
#go to the settings.py file and update your own token from openai
OPENAI_API_KEY = settings['openAIToken']

client = OpenAI(api_key=settings['openAIToken'])
# a simple function to get response from OpenAI API
def generate_image(prompt: str, output="output_image.jpg"):
    try:
        # here you could change "dall-e-3" to "dall-e-2" if you want different functionality. Check the link for more information
        # https://platform.openai.com/docs/guides/images/usage
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1
        )

        # get the url of the generated image
        image_url = response.data[0].url
        # Get image from request
        img_data = requests.get(image_url).content
        output_file_path = Path(__file__).parent / output
        with open(output_file_path, 'wb') as handler:
            handler.write(img_data)

        # return the image url
        return image_url
    except Exception as e:
        # Handle exceptions or errors during the API call or file creation 
        print(f"An error occurred: {str(e)}")
        return None
    