# Función para calcular el total de horas y clasificar la jornada
def calcular_jornada(horas_lista):
    total = sum(horas_lista)  # Suma las horas de lunes a viernes
    
    # Lógica de negocio: Sobretiempo si es mayor a 40 horas
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return total, clasificacion

# Matriz con los recursos y sus horas trabajadas
matriz_recursos = [
    ["July Rodriguez", 8, 9, 8, 8, 10],   # Total: 43 horas -> Sobretiempo
    ["Maximiliano R.", 8, 8, 8, 8, 8],    # Total: 40 horas -> Horario Estándar
    ["Camilo R.", 9, 10, 9, 8, 9],        # Total: 45 horas -> Sobretiempo
    ["Juancho R.", 7, 8, 7, 8, 7]         # Total: 37 horas -> Horario Estándar
]

print("==================================================")
print("REPORTE DE HORAS TRABAJADAS - EVALUACIÓN FINAL POA")
print("==================================================")

# Recorrido de la matriz para procesar a cada persona
for recurso in matriz_recursos:
    nombre = recurso[0]
    horas = recurso[1:]  # Extrae solo los valores numéricos de las horas
    
    # Llamado a la función para obtener el total y la clasificación
    total_horas, jornada = calcular_jornada(horas)
    
    # Imprimir la salida requerida por la guía
    print(f"Recurso: {nombre:<15} | Total: {total_horas} hrs | Jornada: {jornada}")

print("==================================================")