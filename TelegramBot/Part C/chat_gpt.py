import sys
from openai import OpenAI

sys.path.append('../TelegramBot')
from settings import settings
#go to the settings.py file and update your own token from openai
OPENAI_API_KEY = settings["openAIToken"]

client = OpenAI(api_key=OPENAI_API_KEY)
# a simple function to get response from OpenAI API
def response(prompt):
    try:
        #here you can change "gpt-3.5-turbo" to "gpt-4" if you have access to the plus version (you should also change your tier in the Limit section of your dev account)
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        # Correctly access the content of the response
        # Access content directly without using ['content']
        return completion.choices[0].message.content
    except Exception as e:
        # Handle exceptions or errors during the API call
        print(f"An error occurred: {str(e)}")
        return None
    