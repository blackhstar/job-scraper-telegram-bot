from cmath import e
from scraper import buscar_empleos
from notificador import enviar_mensaje_telegram
import os

def ejecutar_app():
    cargo = os.getenv("PUESTO_BUSCADO")
    ubicacion = os.getenv("UBICACION_BUSCADA")
    pagina = os.getenv("NOMBRE_PAGINA")
    
    print(f"Buscando vacantes para {cargo}...")
    df_empleos = buscar_empleos(cargo, ubicacion)
    
    if df_empleos is not None and not df_empleos.empty:
        primeros_empleos = df_empleos.head(3)
        
        mensaje = f"🚀 **Nuevas vacantes encontradas en {pagina} para {cargo}:**\n\n"
        for index, row in primeros_empleos.iterrows():
            mensaje += f"🔹 **{row['Título']}** en {row['Empresa']}\n"
            mensaje += f"   **{row['Sueldo']}**\n"
        
        enviar_mensaje_telegram(mensaje)
    else:
        print("No se encontraron nuevas vacantes.")
        enviar_mensaje_telegram("No se encontraron nuevas vacantes.")

if __name__ == "__main__":
    ejecutar_app()