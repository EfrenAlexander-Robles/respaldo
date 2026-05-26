import tkinter as tk
import math

# Fórmulas de volúmenes
def volumen_cubo(lado):
    return lado ** 3

def volumen_cilindro(radio, altura):
    return math.pi * radio ** 2 * altura

def volumen_piramide_cuadrada(lado, altura):
    return (1/3) * lado**2 * altura

def volumen_esfera(radio):
    return (4/3) * math.pi * radio**3

def volumen_cono(radio, altura):
    return (1/3) * math.pi * radio**2 * altura

def volumen_tronco_piramide(a, b, h):
    return (h/3) * (a**2 + b**2 + a*b)

def volumen_ortoedro(a, b, c):
    return a*b*c

def volumen_tetraedro(a):
    return (a**3)/(6*math.sqrt(2))

def volumen_octaedro(a):
    return (math.sqrt(2)/3) * a**3

def volumen_bicono_cerrado(r, h):
    return 2 * (1/3) * math.pi * r**2 * h

def volumen_prisma_regular(a, h):
    return a * h

def volumen_icosaedro(a):
    return ((5 * (3 + math.sqrt(5))) / 12) * a**3

def volumen_toro(R, r):
    return 2 * math.pi**2 * R * r**2

def volumen_paralelepipedo(a, b, angulo, altura):
    area_base = a * b * math.sin(math.radians(angulo))
    return area_base * altura


def calcular_volumen():
    figura = figura_var.get()
    try:
        if figura == "Cubo":
            lado = float(entradas["Lado"].get())
            res = volumen_cubo(lado)

        elif figura == "Cilindro":
            radio = float(entradas["Radio"].get())
            altura = float(entradas["Altura"].get())
            res = volumen_cilindro(radio, altura)

        elif figura == "Pirámide cuadrada":
            lado = float(entradas["Lado"].get())
            altura = float(entradas["Altura"].get())
            res = volumen_piramide_cuadrada(lado, altura)

        elif figura == "Esfera":
            radio = float(entradas["Radio"].get())
            res = volumen_esfera(radio)

        elif figura == "Cono":
            radio = float(entradas["Radio"].get())
            altura = float(entradas["Altura"].get())
            res = volumen_cono(radio, altura)

        elif figura == "Tronco de pirámide":
            a = float(entradas["Lado Mayor"].get())
            b = float(entradas["Lado Menor"].get())
            h = float(entradas["Altura"].get())
            res = volumen_tronco_piramide(a, b, h)

        elif figura == "Ortoedro":
            a = float(entradas["Largo"].get())
            b = float(entradas["Ancho"].get())
            h = float(entradas["Altura"].get())
            res = volumen_ortoedro(a, b, h)

        elif figura == "Tetraedro":
            a = float(entradas["Lado"].get())
            res = volumen_tetraedro(a)

        elif figura == "Octaedro":
            a = float(entradas["Lado"].get())
            res = volumen_octaedro(a)

        elif figura == "Bicono cerrado":
            r = float(entradas["Radio"].get())
            h = float(entradas["Altura"].get())
            res = volumen_bicono_cerrado(r, h)

        elif figura == "Prisma regular":
            a = float(entradas["Área Base"].get())
            h = float(entradas["Altura"].get())
            res = volumen_prisma_regular(a, h)

        elif figura == "Icosaedro":
            a = float(entradas["Lado"].get())
            res = volumen_icosaedro(a)

        elif figura == "Toro":
            R = float(entradas["Radio Mayor"].get())
            r = float(entradas["Radio Menor"].get())
            res = volumen_toro(R, r)

        elif figura == "Paralelepípedo oblicuo":
            a = float(entradas["a"].get())
            b = float(entradas["b"].get())
            angulo = float(entradas["Ángulo (°)"].get())
            h = float(entradas["Altura"].get())
            res = volumen_paralelepipedo(a, b, angulo, h)

        else:
            resultado_var.set("Seleccione una figura válida.")
            return

        resultado_var.set(f"Fórmula: {formulas[figura]}\nVolumen = {res:.2f}\nEfén Alexander Robles Gomez\n3°I")

    except ValueError:
        resultado_var.set("Error: ingrese valores numéricos válidos.")


ventana = tk.Tk()
ventana.title("Calculadora de Volúmenes")
ventana.geometry("420x400")

figuras = [
    "Cubo", "Cilindro", "Pirámide cuadrada", "Esfera", "Cono",
    "Tronco de pirámide", "Ortoedro", "Tetraedro", "Octaedro",
    "Bicono cerrado", "Prisma regular", "Icosaedro", "Toro",
    "Paralelepípedo oblicuo"
]

# Fórmulas para mostrar en pantalla
formulas = {
    "Cubo": "V = a³",
    "Cilindro": "V = π · r² · h",
    "Pirámide cuadrada": "V = (1/3) · a² · h",
    "Esfera": "V = (4/3) · π · r³",
    "Cono": "V = (1/3) · π · r² · h",
    "Tronco de pirámide": "V = (h/3) · (a² + b² + ab)",
    "Ortoedro": "V = a · b · h",
    "Tetraedro": "V = a³ / (6√2)",
    "Octaedro": "V = (√2 / 3) · a³",
    "Bicono cerrado": "V = 2 · (1/3) · π · r² · h",
    "Prisma regular": "V = Área_base · h",
    "Icosaedro": "V = [5(3+√5)/12] · a³",
    "Toro": "V = 2 · π² · R · r²",
    "Paralelepípedo oblicuo": "V = a · b · sen(θ) · h"
}

figura_var = tk.StringVar()
#figura_var.set(figuras[0])

tk.Label(ventana, text="Selecciona una figura:").pack(pady=10)
tk.OptionMenu(ventana, figura_var, *figuras).pack(pady=5)

frame_entradas = tk.Frame(ventana)
frame_entradas.pack()

entradas = {}

def agregar_campo(nombre):
    tk.Label(frame_entradas, text=nombre+":").pack()
    e = tk.Entry(frame_entradas)
    e.pack()
    entradas[nombre] = e

def actualizar_campos(*args):
    for w in frame_entradas.winfo_children():
        w.destroy()
    entradas.clear()

    f = figura_var.get()
    if f == "Cubo": agregar_campo("Lado")
    elif f == "Cilindro": agregar_campo("Radio"); agregar_campo("Altura")
    elif f == "Pirámide cuadrada": agregar_campo("Lado"); agregar_campo("Altura")
    elif f == "Esfera": agregar_campo("Radio")
    elif f == "Cono": agregar_campo("Radio"); agregar_campo("Altura")
    elif f == "Tronco de pirámide": agregar_campo("Lado Mayor"); agregar_campo("Lado Menor"); agregar_campo("Altura")
    elif f == "Ortoedro": agregar_campo("Largo"); agregar_campo("Ancho"); agregar_campo("Altura")
    elif f == "Tetraedro": agregar_campo("Lado")
    elif f == "Octaedro": agregar_campo("Lado")
    elif f == "Bicono cerrado": agregar_campo("Radio"); agregar_campo("Altura")
    elif f == "Prisma regular": agregar_campo("Área Base"); agregar_campo("Altura")
    elif f == "Icosaedro": agregar_campo("Lado")
    elif f == "Toro": agregar_campo("Radio Mayor"); agregar_campo("Radio Menor")
    elif f == "Paralelepípedo oblicuo": agregar_campo("a"); agregar_campo("b"); agregar_campo("Ángulo (°)"); agregar_campo("Altura")

figura_var.trace("w", actualizar_campos)
actualizar_campos()

tk.Button(ventana, text="Calcular Volumen", command=calcular_volumen).pack(pady=10)

resultado_var = tk.StringVar()
tk.Label(ventana, textvariable=resultado_var).pack(pady=10)

ventana.mainloop()