from flask import Flask, request, jsonify
import requests
from flask_cors import CORS
import urllib3

# Отключаем предупреждения о небезопасном соединении (для обхода проверки сертификата)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)
CORS(app)

MAX_TOKEN = "f9LHodD0cOIfSTqmcR1qQoLKciPqngxQBr1sMix8xOk4epuITVw_p7Ny9ts75Efcub-5Q1nG3lB-6jPDTDhA"
MY_USER_ID = 9158653 

@app.route('/', methods=['POST'])
def receive_form():
    data = request.form
    name = data.get('parent_name', 'Не указано')
    phone = data.get('phone', 'Не указан')
    direction = data.get('direction', 'Не выбран')

    message = f"🔥 Новая заявка!\n\n👤 Имя: {name}\n📞 Телефон: {phone}\n📚 Направление: {direction}"

    try:
        # Используем правильный домен
        url = "https://platform-api2.max.ru/messages" 
        
        # ВАЖНО: MAX теперь требует передавать токен просто в заголовке Authorization (без Bearer)
        headers = {"Authorization": MAX_TOKEN}
        
        # ВАЖНО: user_id передается в параметрах запроса (URL), а текст в теле
        params = {"user_id": MY_USER_ID}
        payload = {"text": message}
        
        # Отправляем запрос с параметром verify=False (отключаем проверку сертификата)
        response = requests.post(url, headers=headers, params=params, json=payload, verify=False)
        
        if response.status_code == 200:
            return jsonify({"status": "success"}), 200
        else:
            print(f"Ошибка MAX: {response.text}")
            return jsonify({"status": "error", "message": response.text}), 500
            
    except Exception as e:
        print(f"Ошибка: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
