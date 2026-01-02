import requests
import os
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv()

def enviar_mensaje_telegram(mensaje):
    token = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": mensaje,
        "parse_mode": "Markdown"
    }
    
    try:
        response = requests.post(url, data=payload)
        response.raise_for_status()
        print("¡Notificación enviada con éxito!")
    except Exception as e:
        print(f"Error al enviar notificación: {e}")