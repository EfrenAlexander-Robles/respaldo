# Proyecto MySQL

Este proyecto es una aplicación Python para gestionar conexiones y operaciones en una base de datos MySQL con encriptación de credenciales.

## Descripción

El proyecto proporciona una solución segura para:
- Conectar a servidores MySQL remotos
- Encriptar y almacenar credenciales de forma segura
- Realizar operaciones CRUD (Create, Read, Update, Delete) en la base de datos
- Manejar consultas SQL de manera eficiente

## Estructura del Proyecto

```
mysql/
├── Constants.py      # Configuración y encriptación de credenciales
├── MyDataBase.py     # Clase para manejar conexiones a MySQL
├── CRUD.py          # Operaciones CRUD en la base de datos
├── TestCon.py       # Script de prueba de conexión
└── secret.key       # Archivo de clave de encriptación (generado automáticamente)
```

## Requisitos

- Python 3.8+
- Dependencias listadas en `requirements.txt`

## Instalación

1. Clonar o descargar el proyecto
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Configuración

### Credenciales Seguras

Las credenciales de la base de datos se almacenan encriptadas en `Constants.py`:

```python
from Constants import Constants

const = Constants()
host = const.decrypt(Constants.e_host)
port = int(const.decrypt(Constants.e_port))
database = const.decrypt(Constants.e_database)
user = const.decrypt(Constants.e_user)
password = const.decrypt(Constants.e_password)
```

La clave de encriptación se genera automáticamente en el primer uso y se guarda en `secret.key`.

## Uso

### Probar la Conexión

```bash
python TestCon.py
```

### Usar CRUD

```python
from CRUD import CRUD

crud = CRUD()

# Crear un perfil
crud.create_profile(
    name="Juan", 
    alias="juan123",
    token="token_aqui",
    birthdate="1990-01-01",
    email="juan@example.com",
    lang_code="es",
    routine="Daily",
    alarm=True,
    inactivity_time=30,
    inactivity_type="logout"
)

# Obtener perfiles
profiles = crud.get_profile()
print(profiles)

# Actualizar perfil
crud.update_profile(
    name="Juan Actualizado",
    alias="juan123",
    token="token_nuevo",
    birthdate="1990-01-01",
    email="juan_new@example.com",
    lang_code="es",
    routine="Daily",
    alarm=True,
    inactivity_time=30,
    inactivity_type="logout",
    idx=1
)

# Eliminar perfil
crud.delete_profile(idx=1)
```

## Módulos Principales

### Constants.py
Gestiona las credenciales encriptadas y proporciona métodos para encriptar/desencriptar datos.

**Métodos:**
- `generate_and_save_key()`: Genera una nueva clave de encriptación
- `load_key()`: Carga la clave (la genera si no existe)
- `encrypt()`: Encripta una cadena
- `decrypt()`: Desencripta una cadena

### MyDataBase.py
Maneja la conexión a la base de datos MySQL.

**Métodos:**
- `__init__()`: Establece la conexión
- `query()`: Ejecuta una consulta SQL
- `close()`: Cierra la conexión

### CRUD.py
Implementa operaciones CRUD para la tabla de perfiles.

**Métodos:**
- `create_profile()`: Crea un nuevo perfil
- `get_profile()`: Obtiene todos los perfiles
- `set_profile()`: Alias para crear perfil
- `update_profile()`: Actualiza un perfil existente
- `delete_profile()`: Elimina un perfil

## Seguridad

⚠️ **Importante:**
- El archivo `secret.key` contiene la clave de encriptación y debe mantenerse seguro
- No compartir `secret.key` públicamente
- Las credenciales están encriptadas pero el archivo de clave debe protegerse

## Notas

- La conexión usa charset UTF-8MB4 para soporte de caracteres especiales
- Los timeouts están configurados a 10 segundos
- Las operaciones se hacen automáticamente commit en la base de datos

## Autor

Proyecto de gestión de base de datos MySQL segura.
