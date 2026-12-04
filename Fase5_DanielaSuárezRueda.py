# ==============================================================================
# Nombre del estudiante: Daniela Suárez Rueda
# Grupo: 2204
# Programa: Ingeniería Multimedia
# Código Fuente: Autoría propia
# Fase 5 - Problema 5: Horas semanales por recurso
# ==============================================================================

# Constantes
LIMITE_HORAS_SEMANALES = 40
CLASIFICACION_SOBRETIEMPO = "Sobretiempo"
CLASIFICACION_ESTANDAR = "Horario estándar"


matriz_recursos = [
    ["Laura", 8, 7.5, 9, 8, 8],     # fila en posición 0    
    ["Andrés", 7, 8, 8.5, 7, 9],    # fila en posición 1
    ["Elliot", 9, 8.5, 8, 9, 8],    # fila en posición 2
    ["Daniela", 8.5, 9, 7, 8, 8.5] # fila en posición 3
]

print("========================================================")
print("   SISTEMA DE CÁLCULO DE JORNADA SEMANAL POR RECURSO    ")
print("========================================================\n")

# Calcula la jornada semanales trabajadas por cada recurso en la matriz.

"""..."""
def clasificar_jornada(total_horas):
    if total_horas > LIMITE_HORAS_SEMANALES:
        return CLASIFICACION_SOBRETIEMPO
    else:
        return CLASIFICACION_ESTANDAR

"""..."""    
def mostrar_reporte(matriz_recursos):
    print("Reporte de horas semanales por recurso:\n")
    for fila in matriz_recursos:
        nombre = fila[0]
        horas_dias = fila[1:]

# verificar que todos los elementos de horas_dias sean números (int o float) y no booleanos
        if not all(isinstance(h, (int, float)) and not isinstance(h, bool) for h in horas_dias):
            print(f"Recurso: {nombre} -> Error: Las horas deben ser números.")
            continue

        if any(h < 0 for h in horas_dias):
            print(f"Recurso: {nombre} -> Error: Horas negativas.")
            continue

        total_horas = sum(horas_dias)
        clasificacion = clasificar_jornada(total_horas)
        print(
            f"Recurso: {nombre}, Total de horas: {total_horas} | " 
            f"Clasificación: {clasificacion}"
        )


"""..."""
def main():
    mostrar_reporte(matriz_recursos)

if __name__ == "__main__":
    main()

# Fin
