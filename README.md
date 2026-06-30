# Sistema Modular de Configuración y Gestión de Usuarios

## Descripción
Aplicación modular en Python que permite gestionar usuarios desde consola utilizando entornos virtuales, gestión de dependencias, variables de entorno y modularización profesional.

## Estructura del Proyecto

```
sistema_usuarios/
│── app/
│   │── __init__.py
│   │── usuarios/
│   │   │── __init__.py
│   │   │── gestor.py
│   │   │── validaciones.py
│   │
│   │── config/
│   │   │── __init__.py
│   │   │── settings.py
│
│── .env
│── .env.example
│── main.py
│── requirements.txt
│── README.md
```

## Instalación y Configuración

### 1. Crear el Entorno Virtual

#### En Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### En macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar el Proyecto

```bash
python main.py
```

## Variables de Entorno

El archivo `.env` contiene las variables de configuración:

```
APP_NAME=Sistema Usuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

**Nota:** El archivo `.env.example` muestra el formato de las variables de entorno.

## Funcionalidades

El sistema permite:

- **Registrar usuarios:** Con validaciones de nombre, email y edad.
- **Listar usuarios:** Muestra todos los usuarios registrados.
- **Buscar usuarios:** Busca un usuario por su email.
- **Validar datos:** Validaciones integradas en cada registro.
- **Manejar errores:** Manejo de excepciones y mensajes personalizados.

## Módulos y Paquetes

### `app/usuarios/validaciones.py`
Contiene las funciones de validación:
- `validar_nombre()` - Valida nombres no vacíos con mínimo 3 caracteres.
- `validar_email()` - Valida el formato del email.
- `validar_edad()` - Valida que la edad sea entre 18 y 120 años.

### `app/usuarios/gestor.py`
Contiene la clase `GestorUsuarios`:
- `registrar_usuario()` - Registra un nuevo usuario.
- `listar_usuarios()` - Lista todos los usuarios.
- `buscar_usuario()` - Busca un usuario por email.

### `app/config/settings.py`
Carga las variables de entorno usando `python-dotenv`:
- `load_settings()` - Lee las variables del archivo `.env`.

## Cómo Usar el Sistema

1. Activa el entorno virtual.
2. Instala las dependencias.
3. Ejecuta `python main.py`.
4. Selecciona una opción del menú:
   - **1:** Registrar usuario
   - **2:** Listar usuarios
   - **3:** Buscar usuario
   - **4:** Salir

## Ventajas de la Modularización

- **Separación de responsabilidades:** Cada módulo tiene una función específica.
- **Reutilización de código:** Los módulos pueden usarse en otros proyectos.
- **Mantenibilidad:** Facilita la modificación y actualización del código.
- **Escalabilidad:** Permite agregar nuevas funcionalidades sin afectar el código existente.

## Importancia de Aislar Dependencias

- **Evita conflictos:** Cada proyecto tiene sus propias versiones de librerías.
- **Portabilidad:** El proyecto funciona en diferentes máquinas con las mismas versiones.
- **Limpieza:** Solo instala lo necesario para el proyecto.
- **Seguridad:** Reduce la exposición a vulnerabilidades innecesarias.

## Uso Seguro de Variables de Entorno

- **Nunca comitear `.env`:** Las credenciales y configuración sensible no se deben guardar en Git.
- **Usar `.env.example`:** Proporciona un template para los desarrolladores.
- **Validación:** Siempre validar que las variables necesarias estén presentes.
- **Acceso controlado:** Solo cargar variables necesarias para el funcionamiento.

## Dependencias

- `python-dotenv==1.0.0` - Para cargar variables de entorno desde archivos `.env`.

## Autor

Proyecto desarrollado como actividad integradora.

## Licencia

MIT
