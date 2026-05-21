import json
from google import genai

# Читаємо ключ доступу із вашого JSON файлу
with open('config.json', 'r', encoding='utf-8') as f:
    config = json.load(f)

# Ініціалізуємо новий клієнт Google GenAI
client = genai.Client(api_key=config['api_key'])

try:
    # Запит до актуальної моделі за новим стандартом
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents='Напиши цікавий текст для файлу',
    )
    
    # Записуємо отриманий текст у файл
    output_path = "результат.txt"
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(response.text)
        
    print("Успіх! Новий ШІ згенерував текст у файл 'результат.txt'")

except Exception as e:
    print(f"Виникла помилка: {e}")

