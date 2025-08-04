from ibm_watson import VisualRecognitionV3
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

# ✏️ Replace with your credentials
API_KEY = "YOUR_VISUAL_API_KEY"
URL = "YOUR_VISUAL_SERVICE_URL"

authenticator = IAMAuthenticator(API_KEY)
visual_recognition = VisualRecognitionV3(
    version='2018-03-19',
    authenticator=authenticator
)
visual_recognition.set_service_url(URL)

def analyze_image(image_path):
    with open(image_path, 'rb') as img:
        result = visual_recognition.classify(
            images_file=img,
            threshold='0.6',
            classifier_ids='default'
        ).get_result()

    items = []
    try:
        classes = result['images'][0]['classifiers'][0]['classes']
        for food in classes:
            items.append(food['class'])
    except:
        items.append("Unknown item")
    return items
