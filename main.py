# Sistema de Gestión de Estudiantes y Calificaciones
# Script principal con menú interactivo y lógica base

import os
from datetime import datetime

# ============================================================================
# ESTRUCTURAS DE DATOS - Almacenamiento en memoria
# ============================================================================

# Lista de diccionarios para almacenar estudiantes
estudiantes = []

# Diccionario para almacenar calificaciones por estudiante
calificaciones = {}

# Contador para generar IDs únicos
contador_estudiantes = 0


# ============================================================================
# FUNCIONES AUXILIARES - Utilidades y búsqueda
# ============================================================================

def generar_id_estudiante():
    """Genera un ID único para cada estudiante."""
    global contador_estudiantes
    contador_estudiantes += 1
    return f"EST{contador_estudiantes:03d}"


def obtener_estudiante_por_id(id_estudiante):
    """Busca y retorna un estudiante por su ID."""
    for estudiante in estudiantes:
        if estudiante['id'] == id_estudiante:
            return estudiante
    return None


def estudiante_existe(id_estudiante):
    """Verifica si un estudiante existe en el sistema."""
    return obtener_estudiante_por_id(id_estudiante) is not None


def limpiar_pantalla():
    """Limpia la pantalla de la consola."""
    os.system('cls' if os.name == 'nt' else 'clear')


def imprimir_separador(caracter="=", longitud=70):
    """Imprime una línea separadora."""
    print(caracter * longitud)


# ============================================================================
# FUNCIONES DE REGISTRO - Registrar datos
# ============================================================================

def registrar_estudiante():
    """
    Registra un nuevo estudiante en el sistema.
    Solicita nombre, edad y grado al usuario.
    """
    print("\n")
    imprimir_separador()
    print("REGISTRAR NUEVO ESTUDIANTE")
    imprimir_separador()
    
    # Captura de datos del estudiante
    nombre = input("Nombre del estudiante: ").strip()
    
    # Validación del nombre
    while not nombre or len(nombre) < 3:
        print("❌ El nombre debe tener al menos 3 caracteres.")
        nombre = input("Nombre del estudiante: ").strip()
    
    # Captura de edad
    try:
        edad = int(input("Edad: "))
        while edad < 5 or edad > 100:
            print("❌ La edad debe estar entre 5 y 100 años.")
            edad = int(input("Edad: "))
    except ValueError:
        print("❌ La edad debe ser un número válido.")
        return
    
    # Captura de grado
    try:
        grado = int(input("Grado (1-12): "))
        while grado < 1 or grado > 12:
            print("❌ El grado debe estar entre 1 y 12.")
            grado = int(input("Grado (1-12): "))
    except ValueError:
        print("❌ El grado debe ser un número válido.")
        return
    
    # Generación de ID único
    id_estudiante = generar_id_estudiante()
    
    # Creación del diccionario del estudiante
    nuevo_estudiante = {
        'id': id_estudiante,
        'nombre': nombre,
        'edad': edad,
        'grado': grado,
        'fecha_registro': datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    
    # Agregar a la lista de estudiantes
    estudiantes.append(nuevo_estudiante)
    
    # Inicializar diccionario de calificaciones para el estudiante
    calificaciones[id_estudiante] = {}
    
    print(f"\n✓ Estudiante registrado exitosamente con ID: {id_estudiante}")
    input("\nPresione Enter para continuar...")


def registrar_calificacion():
    """
    Registra una calificación para un estudiante existente.
    Solicita ID del estudiante, asignatura y nota.
    """
    print("\n")
    imprimir_separador()
    print("REGISTRAR CALIFICACIÓN")
    imprimir_separador()
    
    # Solicitar ID del estudiante
    id_estudiante = input("ID del estudiante: ").strip()
    
    # Validar que el estudiante existe
    if not estudiante_existe(id_estudiante):
        print(f"❌ No existe estudiante con ID {id_estudiante}")
        input("\nPresione Enter para continuar...")
        return
    
    # Mostrar nombre del estudiante
    estudiante = obtener_estudiante_por_id(id_estudiante)
    print(f"Estudiante: {estudiante['nombre']}")
    
    # Solicitar asignatura
    asignatura = input("Asignatura: ").strip()
    while not asignatura or len(asignatura) < 2:
        print("❌ La asignatura debe tener al menos 2 caracteres.")
        asignatura = input("Asignatura: ").strip()
    
    # Solicitar calificación
    try:
        calificacion = float(input("Calificación (0-100): "))
        while calificacion < 0 or calificacion > 100:
            print("❌ La calificación debe estar entre 0 y 100.")
            calificacion = float(input("Calificación (0-100): "))
    except ValueError:
        print("❌ Ingrese una calificación numérica válida.")
        return
    
    # Almacenar calificación
    if asignatura not in calificaciones[id_estudiante]:
        calificaciones[id_estudiante][asignatura] = []
    
    calificaciones[id_estudiante][asignatura].append(calificacion)
    
    print(f"\n✓ Calificación registrada: {asignatura} = {calificacion}")
    input("\nPresione Enter para continuar...")


# ============================================================================
# FUNCIONES DE CONSULTA - Mostrar datos
# ============================================================================

def listar_estudiantes():
    """Muestra todos los estudiantes registrados en el sistema."""
    print("\n")
    imprimir_separador()
    print("LISTADO DE ESTUDIANTES")
    imprimir_separador()
    
    if not estudiantes:
        print("\n❌ No hay estudiantes registrados.")
        input("\nPresione Enter para continuar...")
        return
    
    print(f"\n{'ID':<10} {'Nombre':<25} {'Edad':<6} {'Grado':<6}")
    imprimir_separador("-", 50)
    
    for estudiante in estudiantes:
        print(f"{estudiante['id']:<10} {estudiante['nombre']:<25} "
              f"{estudiante['edad']:<6} {estudiante['grado']:<6}")
    
    input("\nPresione Enter para continuar...")


def ver_calificaciones_estudiante():
    """
    Muestra todas las calificaciones de un estudiante específico.
    Permite ver notas por asignatura.
    """
    print("\n")
    imprimir_separador()
    print("VER CALIFICACIONES DE ESTUDIANTE")
    imprimir_separador()
    
    id_estudiante = input("ID del estudiante: ").strip()
    
    # Validar existencia
    if not estudiante_existe(id_estudiante):
        print(f"❌ No existe estudiante con ID {id_estudiante}")
        input("\nPresione Enter para continuar...")
        return
    
    # Obtener datos
    estudiante = obtener_estudiante_por_id(id_estudiante)
    califs = calificaciones.get(id_estudiante, {})
    
    print(f"\nEstudiante: {estudiante['nombre']}")
    print(f"ID: {id_estudiante}")
    
    if not califs:
        print("❌ No hay calificaciones registradas para este estudiante.")
        input("\nPresione Enter para continuar...")
        return
    
    print(f"\n{'Asignatura':<30} {'Calificaciones':<30}")
    imprimir_separador("-", 60)
    
    for asignatura, notas in califs.items():
        notas_str = ", ".join([f"{n:.1f}" for n in notas])
        print(f"{asignatura:<30} {notas_str:<30}")
    
    input("\nPresione Enter para continuar...")


# ============================================================================
# FUNCIONES DE CÁLCULO - Estadísticas
# ============================================================================

def calcular_promedio(id_estudiante, asignatura=None):
    """
    Calcula el promedio de calificaciones.
    Si asignatura es None, calcula promedio total.
    Si asignatura es imputada, calcula promedio de esa asignatura.
    
    Retorna el promedio o None si no hay calificaciones.
    """
    if id_estudiante not in calificaciones:
        return None
    
    califs = calificaciones[id_estudiante]
    
    if asignatura is None:
        # Promedio de todas las calificaciones
        todas_notas = []
        for notas in califs.values():
            todas_notas.extend(notas)
        
        if not todas_notas:
            return None
        
        return sum(todas_notas) / len(todas_notas)
    else:
        # Promedio de una asignatura específica
        if asignatura not in califs or not califs[asignatura]:
            return None
        
        notas = califs[asignatura]
        return sum(notas) / len(notas)


def ver_promedio():
    """
    Muestra el promedio general de un estudiante
    y el promedio por asignatura.
    """
    print("\n")
    imprimir_separador()
    print("VER PROMEDIO GENERAL")
    imprimir_separador()
    
    id_estudiante = input("ID del estudiante: ").strip()
    
    # Validar existencia
    if not estudiante_existe(id_estudiante):
        print(f"❌ No existe estudiante con ID {id_estudiante}")
        input("\nPresione Enter para continuar...")
        return
    
    # Obtener datos
    estudiante = obtener_estudiante_por_id(id_estudiante)
    califs = calificaciones.get(id_estudiante, {})
    
    print(f"\nEstudiante: {estudiante['nombre']}")
    print(f"ID: {id_estudiante}")
    
    if not califs:
        print("❌ No hay calificaciones registradas para este estudiante.")
        input("\nPresione Enter para continuar...")
        return
    
    # Promedio general
    promedio_general = calcular_promedio(id_estudiante)
    
    print(f"\n{'Asignatura':<30} {'Promedio':<10}")
    imprimir_separador("-", 40)
    
    for asignatura in califs:
        promedio = calcular_promedio(id_estudiante, asignatura)
        if promedio is not None:
            print(f"{asignatura:<30} {promedio:>8.2f}")
    
    # Mostrar promedio general
    imprimir_separador("-", 40)
    print(f"{'PROMEDIO GENERAL':<30} {promedio_general:>8.2f}")
    
    # Desempeño
    if promedio_general >= 90:
        desempeño = "Excelente"
    elif promedio_general >= 80:
        desempeño = "Muy Bueno"
    elif promedio_general >= 70:
        desempeño = "Bueno"
    elif promedio_general >= 60:
        desempeño = "Regular"
    else:
        desempeño = "Deficiente"
    
    print(f"Desempeño: {desempeño}")
    
    input("\nPresione Enter para continuar...")


# ============================================================================
# MENÚ PRINCIPAL - Control del programa
# ============================================================================

def mostrar_menu():
    """Muestra el menú principal del sistema."""
    limpiar_pantalla()
    imprimir_separador()
    print(" " * 20 + "SISTEMA DE GESTIÓN DE ESTUDIANTES")
    imprimir_separador()
    print("\n1. Registrar nuevo estudiante")
    print("2. Registrar calificación")
    print("3. Ver estudiantes")
    print("4. Ver calificaciones de un estudiante")
    print("5. Ver promedio general")
    print("6. Salir")
    imprimir_separador()
    return input("\nSeleccione una opción (1-6): ").strip()


def ejecutar_programa():
    """
    Ciclo principal del programa.
    Ejecuta el menú en bucle hasta que el usuario presione "Salir".
    """
    while True:
        opcion = mostrar_menu()
        
        # Manejo de opciones del menú
        if opcion == "1":
            registrar_estudiante()
        
        elif opcion == "2":
            registrar_calificacion()
        
        elif opcion == "3":
            listar_estudiantes()
        
        elif opcion == "4":
            ver_calificaciones_estudiante()
        
        elif opcion == "5":
            ver_promedio()
        
        elif opcion == "6":
            print("\n✓ Gracias por usar el sistema. ¡Hasta luego!")
            break
        
        else:
            print("\n❌ Opción no válida. Intente de nuevo.")
            input("\nPresione Enter para continuar...")


# ============================================================================
# PUNTO DE ENTRADA - Ejecución del programa
# ============================================================================

if __name__ == "__main__":
    print("Iniciando Sistema de Gestión de Estudiantes...")
    print("Versión 1.0")
    input("\nPresione Enter para comenzar...")
    ejecutar_programa()
