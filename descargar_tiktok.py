from flask import Flask, render_template, request, redirect, url_for
import subprocess

app = Flask(__name__)

def obtener_formatos(url):
    comando = ["yt-dlp", "-F", url]
    resultado = subprocess.run(comando, capture_output=True, text=True)
    return resultado.stdout

def descargar_video(url, formato, output_file="video.mp4"):
    comando = ["yt-dlp", "-o", output_file, "-f", formato, url]
    subprocess.run(comando)

@app.route("/", methods=["GET", "POST"])
def index():
    formatos = None
    mensaje = ""
    if request.method == "POST":
        url = request.form["url"]
        if "ver_formatos" in request.form:
            formatos = obtener_formatos(url)
            return render_template("index.html", url=url, formatos=formatos, mensaje=mensaje)

        elif "descargar" in request.form:
            url = request.form["url"]
            formato = request.form["formato"]
            nombre_archivo = request.form["nombre_archivo"].strip()
            if not nombre_archivo:
                nombre_archivo = "video.mp4"
            if not nombre_archivo.endswith(".mp4"):
                nombre_archivo += ".mp4"

            descargar_video(url, formato, nombre_archivo)
            mensaje = f"Descarga completada como '{nombre_archivo}'"
            return render_template("index.html", url="", formatos=None, mensaje=mensaje)

    return render_template("index.html", formatos=formatos, mensaje=mensaje)

if __name__ == "__main__":
    app.run(debug=True)
