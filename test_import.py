from interprete.ollama_cliente import analizar_intencion, obtener_respuesta_logica

print("Importación exitosa")

print("Intención:", analizar_intencion("abre el navegador"))
print("Respuesta:", obtener_respuesta_logica("¿Cuál es la capital de Francia?"))
