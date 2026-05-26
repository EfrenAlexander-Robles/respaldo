# Archivo: asistente/interprete_vocablos.py
sinonimos = {
    "navegador": ["chrome", "firefox", "edge"],
    "editor": ["notepad", "visual studio code", "code"]
}

def interpretar_comando(comando):
    for clave, lista in sinonimos.items():
        if any(palabra in comando for palabra in lista):
            return f"Entendí que deseas abrir un {clave}."
    return ""