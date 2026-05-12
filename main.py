import os
import requests
from dotenv import load_dotenv

load_dotenv()

endpoint=os.getenv("MY_ENDPOINT")
key=os.getenv("MY_KEY")
#API  endpoint + тип інструменту
analuze_url = endpoint + "/vision/v3.2/analyze"

folder_path = input("Введіть URL зображення: ")

for filename in os.listdir(folder_path):
    if filename.endswith(".jpg") or filename.endswith(".png") or filename.endswith(".jpeg"):
        image_url = os.path.join(folder_path, filename)
        print(f"Обробка зображення: {image_url}")
        with open(image_url, "rb") as image:
            #Параметри
            params = {
                "visualFeatures":"Description,Tags,Objects",
            }

            #Заголовки
            headers ={ 
                "Ocp-Apim-Subscription-Key": key,
                "Content-Type": "application/octet-stream"
            }


            response = requests.post(analuze_url, headers=headers, params=params, data=image)
            #Результат
            result = response.json()

            print(result)

            print("Опис:\n", result["description"]["captions"][0]["text"])
            print("\nТеги:")
            for tag in result["tags"]:
                print("-",tag["name"])      







 