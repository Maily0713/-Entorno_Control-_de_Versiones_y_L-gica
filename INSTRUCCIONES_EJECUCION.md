# INSTRUCCIONES DE EJECUCIÓN

## Quick Start (Inicio Rápido)

### Opción 1: Ejecución Directa (Windows)

```batch
# 1. Abrir CMD o PowerShell en esta carpeta
# 2. Activar entorno virtual
venv\Scripts\activate

# 3. Ejecutar el programa
python main.py
```

### Opción 2: Ejecución Directa (Linux/Mac)

```bash
# 1. Abrir terminal en esta carpeta
# 2. Activar entorno virtual
source venv/bin/activate

# 3. Ejecutar el programa
python main.py
```

## Pasos Detallados

### 1. Verificar que Python está instalado

```bash
python --version
```

Debe mostrar Python 3.8 o superior.

### 2. Clonar o descargar el repositorio

```bash
git clone <URL-del-repositorio>
cd "Entorno, Control de Versiones y Lógica"
```

### 3. Crear entorno virtual (si no existe)

```bash
# Windows
python -m venv venv

# Linux/Mac
python3 -m venv venv
```

### 4. Activar entorno virtual

**Windows (CMD):**
```batch
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

Debería ver `(venv)` al inicio de la línea de comando.

### 5. Instalar dependencias (si hay)

```bash
pip install -r requirements.txt
```

En este proyecto no hay dependencias externas, pero es buena práctica.

### 6. Ejecutar el programa

```bash
python main.py
```

## Verificación de Sintaxis

Para verificar que el archivo Python no tiene errores sin ejecutarlo:

```bash
python -m py_compile main.py
```

Si no muestra error, significa que está correcto.

## Desactivar entorno virtual

```bash
deactivate
```


## Solución de Problemas

### Error: "python no se encuentra"

- En Windows, usar `python` o `python3`
- En Linux/Mac, probablemente sea `python3`

### Error: "No such file or directory: venv"

- Ejecutar paso 3: crear entorno virtual nuevamente

### Error: "El archivo no se puede cargar porque está deshabilitada la ejecución..."

En PowerShell de Windows, ejecutar:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Verificar estructura del proyecto

```bash
# Ver archivos del proyecto
dir

# Ver historial de Git
git log --graph --all --oneline

# Ver todas las ramas
git branch -a

# Ver cambios pendientes
git status
```

## Ejemplo de Sesión

```
Iniciando Sistema de Gestión de Estudiantes...
Versión 1.0

Presione Enter para comenzar...

======================================================================
                   SISTEMA DE GESTIÓN DE ESTUDIANTES
======================================================================

1. Registrar nuevo estudiante
2. Registrar calificación
3. Ver estudiantes
4. Ver calificaciones de un estudiante
5. Ver promedio general
6. Salir

======================================================================

Seleccione una opción (1-6): 1

======================================================================
REGISTRAR NUEVO ESTUDIANTE
======================================================================
Nombre del estudiante: Juan García
Edad: 15
Grado: 9

✓ Estudiante registrado exitosamente con ID: EST001

Presione Enter para continuar...
```

## Documentación Completa

Para información más detallada sobre el proyecto, ver:
- `README.md` - Información general
- `RESUMEN_PROYECTO.md` - Caso de estudio y arquitectura
- `main.py` - Código fuente documentado
