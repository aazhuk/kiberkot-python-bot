from flask import Flask, request, jsonify
import requests
from flask_cors import CORS
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# Явно разрешаем запросы с твоего сайта Netlify
CORS(app, resources={r"/*": {"origins": "*"}})

MAX_TOKEN = "f9LHodD0cOIfSTqmcR1qQoLKciPqngxQBr1sMix8xOk4epuITVw_p7Ny9ts75Efcub-5Q1nG3lB-6jPDTDhA"
MY_USER_ID = 9158653 

@app.route('/', methods=['POST', 'OPTIONS']) # Добавили OPTIONS для безопасности
def receive_form():
    # Если браузер проверяет безопасность (OPTIONS), просто говорим "ОК"
    if request.method == 'OPTIONS':
        return jsonify({"status": "ok"}), 200

    data = request.form
    name = data.get('parent_name', 'Не указано')
    phone = data.get('phone', 'Не указан')
    direction = data.get('direction', 'Не выбран')

    message = f"🔥 Новая заявка!\n\n👤 Имя: {name}\n📞 Телефон: {phone}\n📚 Направление: {direction}"

    try:
        url = f"https://platform-api2.max.ru/messages?user_id={MY_USER_ID}" 
        headers = {"Authorization": MAX_TOKEN}
        payload = {"text": message}
        
        response = requests.post(url, headers=headers, json=payload, verify=False)
        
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
