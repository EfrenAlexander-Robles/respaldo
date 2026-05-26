import subprocess
import winapps
from rapidfuzz import process

class AppManager:
    @staticmethod
    def obtener_apps_instaladas():
        apps = []
        for app in winapps.list_installed():
            if app.name:
                apps.append(app.name)
        return apps

    @staticmethod
    def abrir_aplicacion(nombre_app):
        print(f"[DEBUG] Intentando abrir: {nombre_app}")

        apps_disponibles = AppManager.obtener_apps_instaladas()
        mejor_coincidencia = process.extractOne(nombre_app, apps_disponibles)

        if mejor_coincidencia and mejor_coincidencia[1] > 70:
            print(f"[DEBUG] Mejor coincidencia: {mejor_coincidencia}")
            for app in winapps.list_installed():
                if app.name == mejor_coincidencia[0]:
                    # Intenta con la ruta de instalación
                    if app.install_location:
                        print(f"[DEBUG] Intentando abrir desde install_location: {app.install_location}")
                        try:
                            subprocess.Popen(app.install_location, shell=True)
                            return f"Abrí {app.name} desde su ubicación."
                        except Exception as e:
                            print(f"[ERROR] No se pudo abrir desde install_location: {e}")

                    # Intenta con el comando de desinstalación si contiene .exe
                    if app.uninstall_string and ".exe" in app.uninstall_string:
                        print(f"[DEBUG] Intentando abrir desde uninstall_string: {app.uninstall_string}")
                        try:
                            subprocess.Popen(app.uninstall_string, shell=True)
                            return f"Abrí {app.name} desde la cadena de desinstalación."
                        except Exception as e:
                            print(f"[ERROR] No se pudo abrir desde uninstall_string: {e}")

            return "Encontré la aplicación pero no se pudo ejecutar correctamente."
        else:
            print("[DEBUG] No se encontró coincidencia relevante.")
            return "No encontré la aplicación que mencionaste."
