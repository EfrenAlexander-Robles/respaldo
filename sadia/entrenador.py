import json
import os

RUTA_ENTRENAMIENTO = os.path.join("memoria", "entrenamiento.json")

def cargar_entrenamiento():
    if os.path.exists(RUTA_ENTRENAMIENTO):
        with open(RUTA_ENTRENAMIENTO, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def guardar_entrenamiento(data):
    with open(RUTA_ENTRENAMIENTO, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def entrenar_nuevo_comando():
    print("=== ENTRENAMIENTO DE COMANDO PERSONALIZADO ===")
    frase = input("Frase que el usuario dirá: ").strip().lower()
    accion = input("Tipo de acción (abrir_aplicacion, responder, etc.): ").strip()

    detalles = {}
    if accion == "abrir_aplicacion":
        detalles["nombre"] = input("Nombre de la aplicación a abrir: ").strip()
    elif accion == "responder":
        detalles["respuesta"] = input("Respuesta que debe dar la IA: ").strip()
    else:
        print("Acción no reconocida. Solo se admiten: abrir_aplicacion, responder")
        return

    datos = cargar_entrenamiento()
    datos[frase] = {"accion": accion, **detalles}
    guardar_entrenamiento(datos)
    print(f"✅ Comando '{frase}' entrenado con éxito.")

if __name__ == '__main__':
    entrenar_nuevo_comando()
