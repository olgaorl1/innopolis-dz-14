from yandex_cloud_ml_sdk import YCloudML
from dotenv import load_dotenv
import os

load_dotenv()

YC_SECRET_KEY = os.getenv("YC_SECRET_KEY", "Ваш апи ключ")
YC_FOLDER_ID = os.getenv("YC_FOLDER_ID", "ID вашего кластера")

sdk = YCloudML(
    folder_id=YC_FOLDER_ID,
    auth=YC_SECRET_KEY,
)
