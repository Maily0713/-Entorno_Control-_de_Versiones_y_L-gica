# Sistema de Gestión de Estudiantes y Calificaciones

## Descripción

Sistema educativo para registrar, gestionar y calcular calificaciones de estudiantes. Permite mantener un registro de estudiantes, sus notas en diferentes asignaturas y calcula automáticamente promedios.

## Características

- Registrar nuevos estudiantes
- Registrar calificaciones por asignatura
- Ver registro de estudiantes y sus calificaciones
- Calcular promedio general del estudiante
- Interfaz interactiva por menú

## Requisitos

- Python 3.8+
- Ninguna dependencia externa (vanilla Python)

## Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd "Entorno, Control de Versiones y Logica"
```

### 2. Crear entorno virtual

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python main.py
```

## Estructura del Proyecto

```
├── main.py                    # Aplicación principal
├── README.md                  # Este archivo
├── requirements.txt           # Dependencias del proyecto
├── .gitignore                # Archivos a ignorar en Git
└── RESUMEN_PROYECTO.md        # Descripción del caso de estudio
```

## Uso

Al ejecutar el programa, verá un menú interactivo:

```
=== SISTEMA DE GESTIÓN DE ESTUDIANTES ===
1. Registrar nuevo estudiante
2. Registrar calificación
3. Ver estudiantes
4. Ver calificaciones de un estudiante
5. Ver promedio general
6. Salir
```

## Autor

Estudiante de Programación Python

## Licencia

Proyecto educativo - Libre para uso académico
