# Archivo: api/app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

@app.route("/comando", methods=["POST"])
def procesar_comando():
    data = request.json
    comando = data.get("comando", "").lower()

    # Carga del entrenamiento
    try:
        with open("asistente/entrenamiento.json", "r", encoding="utf-8") as f:
            entrenamientos = json.load(f)
    except FileNotFoundError:
        entrenamientos = []

    for entrada in entrenamientos:
        if entrada["frase"].lower() in comando:
            if entrada["accion"] == "abrir_aplicacion":
                return jsonify({"respuesta": f"Intentando abrir {entrada['valor']}..."})
            elif entrada["accion"] == "respuesta_logica":
                return jsonify({"respuesta": entrada["valor"]})

    return jsonify({"respuesta": "No entendí el comando."})

@app.route("/entrenar", methods=["POST"])
def entrenar():
    datos = request.json
    try:
        with open("asistente/entrenamiento.json", "r+", encoding="utf-8") as f:
            contenido = json.load(f)
            contenido.append(datos)
            f.seek(0)
            json.dump(contenido, f, indent=2, ensure_ascii=False)
        return jsonify({"mensaje": "Entrenamiento guardado exitosamente."})
    except Exception as e:
        return jsonify({"mensaje": f"Error al guardar: {e}"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
