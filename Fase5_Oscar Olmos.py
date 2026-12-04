# 1. Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
registro_horas = [
    ["Ana", 8, 8, 8, 8, 8],      # Total: 40 (Horario estándar)
    ["Carlos", 9, 8, 10, 8, 8],   # Total: 43 (Sobretiempo)
    ["Lucía", 7, 8, 8, 7, 8],     # Total: 38 (Horario estándar)
    ["Mateo", 8, 9, 9, 8, 8]      # Total: 42 (Sobretiempo)
]

# 2. Módulo (función) para calcular horas y clasificar la jornada
def evaluar_jornada(fila_recurso):
    # Extraemos el nombre (índice 0) y sumamos las horas (índices 1 al final)
    nombre = fila_recurso[0]
    total_horas = sum(fila_recurso[1:])
    
    # Lógica de negocio
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
        
    return nombre, total_horas, clasificacion

# 3. Salida: Recorrer la matriz y mostrar los resultados
print("--- Reporte Semanal de Horas ---")
for recurso in registro_horas:
    nombre, horas, estado = evaluar_jornada(recurso)
    print(f"Recurso: {nombre} | Total horas: {horas} | Clasificación: {estado}")
