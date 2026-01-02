import requests
from bs4 import BeautifulSoup
import pandas as pd
import  os

def buscar_empleos(cargo, ubicacion):
    url = f"{os.getenv("PAGINA_BASE")}{cargo}-en-{ubicacion}?sal=5"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    respuesta = requests.get(url, headers=headers)
    
    if respuesta.status_code == 200:
        soup = BeautifulSoup(respuesta.content, 'html.parser')
        puestos = []
        articulos = soup.find_all('article', class_='box_offer')

        for tarjeta in articulos:
            try:
                titulo_tag = tarjeta.find('h2')
                titulo = titulo_tag.find('a').text.strip() if titulo_tag else "Sin título"

                p_empresa = tarjeta.find('p', class_='vm_fx')
                if p_empresa and p_empresa.find('a'):
                    empresa = p_empresa.find('a').text.strip()
                else:
                    empresa = "Empresa Confidencial"

                div_sueldo = tarjeta.find('div', class_='fs13')
                if div_sueldo:
                    sueldo = div_sueldo.get_text(strip=True)
                else:
                    sueldo = "No publicado"


                puestos.append({
                    "Título": titulo,
                    "Empresa": empresa,
                    "Sueldo": sueldo,
                })

            except Exception as e:
                print(f"Error procesando una tarjeta: {e}")
                continue
                
        return pd.DataFrame(puestos)
    else:
        print(f"Error al acceder a la web: {respuesta.status_code}")
        return None