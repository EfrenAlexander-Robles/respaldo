# Archivo: asistente/asistente_local.py
# archivo: asistente_local.py

import pyttsx3
import speech_recognition as sr
import time
import json
from aplicaciones.app_manager import AppManager
from interprete.ollama_cliente import analizar_intencion, obtener_respuesta_logica

class AsistenteLocal:
    def __init__(self):
        try:
            self.engine = pyttsx3.init()
            self.audio_activado = True
        except Exception:
            self.audio_activado = False

        self.recognizer = sr.Recognizer()
        self.entrenamiento = self.cargar_entrenamiento()

    def cargar_entrenamiento(self):
        try:
            with open("asistente/entrenamiento.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"[!] Error al cargar entrenamiento: {e}")
            return []

    def buscar_en_entrenamiento(self, comando):
        for entrada in self.entrenamiento:
            if entrada["frase"].lower() in comando:
                return entrada
        return None

    def ejecutar_entrenamiento(self, entrada):
        if entrada["accion"] == "abrir_aplicacion":
            AppManager.abrir_aplicacion(entrada["valor"])
        elif entrada["accion"] == "respuesta_logica":
            respuesta = entrada["valor"].replace("{hora_actual}", time.strftime("%H:%M"))
            self.hablar(respuesta)
        else:
            self.hablar("No entiendo la acción solicitada.")

    def hablar(self, texto: str):
        print(f"[Asistente] {texto}")
        if self.audio_activado:
            self.engine.say(texto)
            self.engine.runAndWait()

    def escuchar(self):
        with sr.Microphone() as source:
            print("[Asistente] Escuchando...")
            audio = self.recognizer.listen(source)
        try:
            comando = self.recognizer.recognize_google(audio, language="es-MX")
            print(f"[Usuario] {comando}")
            return comando.lower()
        except sr.UnknownValueError:
            self.hablar("No entendí lo que dijiste.")
        except sr.RequestError:
            self.hablar("Error de conexión con el servicio de reconocimiento.")
        return ""

    def procesar_comando(self, comando: str):
        # Paso 1: Verificar si el comando está en el entrenamiento personalizado
        entrada = self.buscar_en_entrenamiento(comando)
        if entrada:
            self.ejecutar_entrenamiento(entrada)
            return

        # Paso 2: Obtener intención con Ollama
        intencion = analizar_intencion(comando)

        # Paso 3: Ejecutar acción según la intención
        if intencion == "abrir_aplicacion":
            AppManager.abrir_aplicacion(comando)
        elif intencion == "respuesta_logica":
            respuesta = obtener_respuesta_logica(comando)
            self.hablar(respuesta)
        else:
            self.hablar("No entendí tu solicitud.")

    def iniciar(self):
        self.hablar("Hola, ¿en qué puedo ayudarte?")
        while True:
            comando = self.escuchar()
            if comando:
                if "salir" in comando:
                    self.hablar("Adiós.")
                    break
                self.procesar_comando(comando)
