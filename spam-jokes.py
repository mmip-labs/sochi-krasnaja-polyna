import requests
import random
import time

from functions import get_name, get_surname, generate_email, get_phone_number
from functions import get_webhook_url, generate_complaints

from data import locations, queries

url = "https://krasnayapolyanaresort.ru/feedback"

sex = ["male", "female"]

# Заголовки
headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
}




# Main programm

# Генерируем жалобу
complaints = generate_complaints()

counter = 1

while True:

    # Получаем случайный пол туриста
    my_choice = random.choice(sex)

    # Получаем фамилию
    surname = get_surname(my_choice)

    complaint_data = f'Приезжайте отдыхать на горнолыжные курорты Северной Кореи! ' \
                     f'Здесь не принято бить гостей, а цены самые умеренные ) ' \
                     f'https://fishki.net/5163931-na-kurorte-v-sochi-roditeljam-zapretili-uchity-sobstvennyh-d.html'
    print(complaint_data)

    # Заполняем JSON объект с данными
    data = {
        'name': get_name(my_choice),
        'fio': surname,
        'phone': get_phone_number(),
        'email': generate_email(surname),
        'location': random.choice(locations),
        'category': random.choice(queries),
        'text': complaint_data,
        'file-feedback-form': "[]",
        'checkbox-polycy': '["agree-policy"]'
    }

    # try:
    #     # Делаем первый запрос, для получения cookie и webhook адреса
    #     response = requests.get(url, headers=headers)
    # except requests.exceptions.RequestException as e:
    #     print(f"Ошибка запроса: {e}")
    #     time.sleep(30)
    #     continue
    #
    # # Cookie
    # my_cookie = response.cookies.values()
    #
    # # Cookei для ответа
    # cookies = {
    #     "_yasc": f"{my_cookie}"
    # }
    #
    # # Формируем webhook URL
    # wh_url = get_webhook_url(response) + '/feedback'
    wh_url = 'https://n8n.krasnayapolyanaresort.ru/webhook/50bd17c1-afe0-4c61-a778-3cc01df5c551/feedback'

    print(data)
    print(wh_url)

    # POST-запрос
    try:
        response = requests.post(
            wh_url,
            json=data,
            #cookies=cookies,
            headers=headers,
            timeout=30
        )
    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")
        time.sleep(30)
        continue

    # Код ответа
    print("Status:", response.status_code)

    # Заголовки ответа
    #print("Headers:", response.headers)

    # Тело ответа
    #print("Response:", response.text)

    # Если сервер вернул JSON
    try:
        result = response.json()
        print("JSON:", result)
    except requests.exceptions.JSONDecodeError:
        print("Ответ не является JSON")


    print(f"\n#################### END CIRCLE {counter} #################\n")
    counter+=1
    time.sleep(45)
