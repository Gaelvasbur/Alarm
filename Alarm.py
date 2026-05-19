import time
import datetime
import webbrowser
import os


def configurar_alarma_youtube(hora_alarma):
    archivo_links = "lista_alarma.txt"

        print(f"Error: No encuentro el archivo {archivo_links}")
        return

    print(f"Alarma configurada para las {hora_alarma}. Esperando...")

    while True:
        ahora = datetime.datetime.now().strftime("%I:%M %p")

        if ahora.upper() == hora_alarma.upper():
            print("¡Hora de despertar! Abriendo YouTube...")

            # 2. Abrimos el archivo y leemos el contenido
            with open(archivo_links, "r") as f:
                # .read() lee todo el contenido y .strip() quita espacios extra
                link = f.read().strip()

            if link:
                webbrowser.open(link)
            else:
                print("El archivo está vacío, no hay link que abrir.")

            break

        # 3. Pausa de 1 segundo para no saturar el procesador
        time.sleep(1)


configurar_alarma_youtube("03:51 pm")