from ibm_watson import AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
import os
from ibm_watson import AssistantV2
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

API_KEY = os.getenv("WATSON_API_KEY")
ASSISTANT_ID = os.getenv("WATSON_ASSISTANT_ID")
URL = os.getenv("WATSON_URL")

authenticator = IAMAuthenticator(API_KEY)
assistant = AssistantV2(
    version='2021-06-14',
    authenticator=authenticator
)
assistant.set_service_url(URL)


authenticator = IAMAuthenticator(API_KEY)
assistant = AssistantV2(
    version='2021-06-14',
    authenticator=authenticator
)
assistant.set_service_url(URL)

# Start session once for the app
session_id = assistant.create_session(assistant_id=ASSISTANT_ID).get_result()["session_id"]

def get_watson_response(message):
    response = assistant.message(
        assistant_id=ASSISTANT_ID,
        session_id=session_id,
        input={'message_type': 'text', 'text': message}
    ).get_result()

    try:
        return response['output']['generic'][0]['text']
    except:
        return "Sorry, I couldn't understand that. Please rephrase."
