from flask import Flask, request, jsonify
import requests
from flask_cors import CORS  # Добавляем библиотеку для безопасности

app = Flask(__name__)
CORS(app)  # Разрешаем сайту общаться с сервером

# ТВОЙ ТОКЕН И ID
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
        url = "https://api.max.ru/bot/v1/messages" 
        headers = {"Authorization": f"Bearer {MAX_TOKEN}"}
        payload = {"chat_id": MY_USER_ID, "text": message}
        
        response = requests.post(url, headers=headers, json=payload)
        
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