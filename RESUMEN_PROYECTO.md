# RESUMEN DEL CASO DE ESTUDIO

## 1. Planteamiento del Problema

### ¿Qué problema resuelve?

En las instituciones educativas, los docentes enfrentan dificultades para:
- Mantener un registro organizado de estudiantes
- Registrar calificaciones de forma segura
- Calcular promedios rápidamente
- Generar reportes por estudiante

### Solución Propuesta

Crear un sistema de gestión de estudiantes y calificaciones que permita:
1. Registrar nuevos estudiantes con información básica
2. Registrar calificaciones en diferentes asignaturas
3. Consultar información de estudiantes
4. Calcular promedios automáticamente
5. Generar reportes simples

## 2. Datos a Almacenar (Vida Real)

### Datos de Estudiantes
- **ID único**: Código de estudiante
- **Nombre**: Nombre completo
- **Edad**: Años del estudiante
- **Grado**: Nivel escolar

### Datos de Calificaciones
- **ID Estudiante**: Referencia al estudiante
- **Asignatura**: Nombre de la materia (Matemáticas, Español, Ciencias, etc.)
- **Calificación**: Nota numérica (0-100)
- **Fecha**: Cuándo se registró

## 3. Arquitectura de Datos

### Estructura Principal (Diccionarios y Listas)

```python
# Estudiantes almacenados como diccionarios en una lista
estudiantes = [
    {
        'id': '001',
        'nombre': 'Juan García',
        'edad': 15,
        'grado': 9
    },
    ...
]

# Calificaciones almacenadas por estudiante
calificaciones = {
    '001': {
        'Matemáticas': [85, 92, 88],
        'Español': [90, 87, 91],
        'Ciencias': [78, 82, 85]
    },
    ...
}
```

## 4. Funcionalidades Principales

1. **registrar_estudiante()**: Agregar nuevo estudiante
2. **registrar_calificacion()**: Agregar nota a un estudiante
3. **obtener_estudiante()**: Buscar estudiante por ID
4. **calcular_promedio()**: Calcular promedio de calificaciones
5. **listar_estudiantes()**: Mostrar todos los estudiantes
6. **generar_reporte()**: Mostrar información completa de un estudiante

## 5. Flujo de Usuarios

```
Usuario
    ↓
Menú Principal (while)
    ├─ Registrar Estudiante → registrar_estudiante()
    ├─ Registrar Calificación → registrar_calificacion()
    ├─ Ver Estudiantes → listar_estudiantes()
    ├─ Ver Calificaciones → generar_reporte()
    ├─ Ver Promedio → calcular_promedio()
    └─ Salir
```

## 6. Ejemplo de Salida Esperada

```
=== SISTEMA DE GESTIÓN DE ESTUDIANTES ===
1. Registrar nuevo estudiante
2. Registrar calificación
3. Ver estudiantes
4. Ver calificaciones de un estudiante
5. Ver promedio general
6. Salir

Seleccione una opción: 1
Nombre del estudiante: Juan García
Edad: 15
Grado: 9

✓ Estudiante registrado con ID: 001

Seleccione una opción: 2
ID del estudiante: 001
Asignatura: Matemáticas
Calificación (0-100): 85

✓ Calificación registrada
```

## 7. Tecnología Utilizada

- **Lenguaje**: Python 3.8+
- **Estructura de Datos**: Diccionarios y Listas
- **Control de Versiones**: Git + GitFlow
- **Entorno**: Python Virtual Environment

## 8. Entregables

- ✓ README.md con instrucciones de instalación
- ✓ .gitignore configurado para Python
- ✓ requirements.txt con dependencias
- ✓ main.py con lógica base funcional
- ✓ 3+ commits en ramas diferentes
- ✓ Merge history documentado
