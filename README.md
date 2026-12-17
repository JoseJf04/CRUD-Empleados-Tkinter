
# Titulo

CRUD de Gestion de Empleados

## Descripcion

CRUD-Empleados-Tkinter es un proyecto desarrollado en Python usando la libreria de CustomTkinter para el diseño de UI y SQLite nativo para la Base de Datos, el mismo es un proyecto personal de practica que simula la gestion de empleados con operaciones basicas CRUD, permite registrar, consultar, actualizar y eliminar informacion de los empleados en la Base de Datos SQLite, usando una ventana de gestion moderna, intuitiva y amigable. 


## Instalación y Ejecución

### 1 Clonar el repositorio

```
git clone https://github.com/JoseJf04/CRUD-Empleados-Tkinter.git
```

### 2 Crear el entorno virtual

```
python -m venv .virtual-env
```

### 3 Activar el entorno virtual (Linux)

```
source .virtual-env/bin/activate
```

### 4 Activar el entorno virtual (Windows)

```
.virtual-env\Scripts\activate
```

### 5 Instalar requerimientos

```
pip install -r requirements.txt
```

### 6 Renombrar archivo de variables de entorno.

Renombrar el archivo '.env.example' por el siguiente '.env'

### 7 Inicialización de Base de Datos

Nota: El proyecto ya incluye un directorio y archivo de base de datos limpio y listo para usar en el siguiente directorio:

```
Database\dbempleados.db
```

En caso de haber eliminado el archivo de base de datos puede crear uno utilizando el siguiente comando:

```
python3 create_tab.py
```

### 8 Execución de la aplicación

```
python3 management_window.py
```

## Configuracion

Puede configurar la direccion de base de datos en el archivo de variables de entorno .env:

DATABASE_PATH = "Nueva Direccion"
