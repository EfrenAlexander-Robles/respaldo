from datetime import datetime
"""
calculemos la curp
usaras el primer apellido, segundo apellido, nombre, fecha de nacimiento, genero, entidad 
federativa de nacimiento y la homoclave

Cómo se arma
Se extraen las primeras letras y vocales de los apellidos y nombre, y la fecha de nacimiento. 
Se añade la letra de género y el código de la entidad federativa de nacimiento. 
Se identifican las primeras consonantes internas del primer y segundo apellido. 
Se agregan dos caracteres asignados por el Registro Nacional de Población para formar la clave 
completa de 18 caracteres. 
"""

def acomodo_fecha(fecha_str):
    formatos = ["%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y", "%Y/%m/%d"]
    for formato in formatos:
        try:
            fecha = datetime.strptime(fecha_str, formato)
            año = fecha.strftime("%y")
            mes = fecha.strftime("%m")
            dia = fecha.strftime("%d")
            return año + mes + dia
        except ValueError:
            continue
    return "fecha no reconocida"


entidades = {
    "AS": "Aguascalientes", "BC": "Baja California", "BS": "Baja California Sur",
    "CC": "Campeche", "CL": "Coahuila", "CM": "Colima", "CS": "Chiapas",
    "CH": "Chihuahua", "DF": "Ciudad de México", "DG": "Durango", "GT": "Guanajuato",
    "GR": "Guerrero", "HG": "Hidalgo", "JC": "Jalisco", "MC": "México",
    "MN": "Michoacán", "MS": "Morelos", "NT": "Nayarit", "NL": "Nuevo León",
    "OC": "Oaxaca", "PL": "Puebla", "QT": "Querétaro", "QR": "Quintana Roo",
    "SP": "San Luis Potosí", "SL": "Sinaloa", "SR": "Sonora", "TC": "Tabasco",
    "TS": "Tamaulipas", "TL": "Tlaxcala", "VZ": "Veracruz", "YN": "Yucatán",
    "ZS": "Zacatecas", "NE": "Nacido en el extranjero"
}


print("\tCalcula tu CURP")
apellido = input("Por favor ingresa tu primer apellido: ").strip()
apellido2 = input("Ingresa tu segundo apellido: ").strip()
name = input("Ingresa tu nombre: ").strip()
nacido = input("¿Cuándo naciste? (ejemplo. 01/01/2000): ").strip()
genero = input("¿Eres hombre o mujer?: ").strip().upper()
print("(Si no naciste en México escribe 'Nacido en el extranjero')")
entidad_federativa = input("¿En qué estado de México naciste?: ").strip().lower()

while True:
    homoclave = input("¿Conoces tu homoclave? (S/N): ").strip().lower()
    if homoclave == "s":
        homoclave = input("Ingresa tu homoclave: ").strip().upper()
        break
    elif homoclave == "n":
        homoclave = "XX"
        print("Continuemos sin ella")
        break
    else:
        print("No se entendió el mensaje. Responde con S o N.")

clave_encontrada = ""
for clave in entidades:
    if entidades[clave].lower() == entidad_federativa:
        clave_encontrada = clave
        break
if clave_encontrada == "":
    clave_encontrada = "NE" 

fecha = acomodo_fecha(nacido)

letra_apellido = apellido[0].upper()
letra_apellido2 = apellido2[0].upper()
letra_nombre = name[0].upper()

datos = [apellido, apellido2, name]
cantidad = 1
resultado = ""
for palabra in datos:
    consonantes = ""
    indice = 1  
    while indice < len(palabra) and len(consonantes) < cantidad:
        letra_actual = palabra[indice].lower()
        if letra_actual in "bcdfghjklmnñpqrstvwxyz":
            consonantes += letra_actual
        indice += 1
    resultado += consonantes.upper()

curp = (letra_apellido + letra_apellido2 + letra_nombre +fecha + genero[0] + clave_encontrada +resultado + homoclave)

print("\nTu CURP sería:", curp)
