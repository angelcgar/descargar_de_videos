import subprocess

def obtener_formatos(url: str) -> str:
    """Obtiene la lista de formatos disponibles para el video."""
    comando = ["yt-dlp", "-F", url]
    resultado = subprocess.run(comando, capture_output=True, text=True)
    return resultado.stdout

def descargar_tiktok_sin_marca_de_agua(url: str, formato, output_file="video.mp4"):
    """
    Descarga un video de TikTok sin marca de agua en el formato seleccionado.

    :param url: URL del video de TikTok.
    :param formato: ID del formato seleccionado.
    :param output_file: Nombre del archivo de salida.
    """
    comando = ["yt-dlp", "-o", output_file, "-f", formato, url]
    subprocess.run(comando)

if __name__ == "__main__":
    url = input("Introduce la URL del video de TikTok: ")

    print("\nObteniendo lista de calidades disponibles...\n")
    formatos = obtener_formatos(url)
    print(formatos)

    formato_seleccionado = input("\nIntroduce el número del formato que deseas descargar: ")

    print(f"\nDescargando video en el formato seleccionado ({formato_seleccionado})...\n")
    descargar_tiktok_sin_marca_de_agua(url, formato_seleccionado)
    print("¡Descarga completada!")
