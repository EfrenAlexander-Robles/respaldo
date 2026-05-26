# Archivo: asistente/evaluador_sistema.py
import psutil

class EvaluadorSistema:
    def ejecutar_diagnostico(self):
        uso_cpu = psutil.cpu_percent()
        uso_ram = psutil.virtual_memory().percent
        if uso_cpu > 85:
            print("Alerta: CPU sobrecargado")
        if uso_ram > 85:
            print("Alerta: Memoria RAM sobrecargada")
