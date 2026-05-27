def calcular_jornada(horas):
    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total_horas, clasificacion


recursos = [
    ["Ana Gómez", 8, 8, 8, 8, 8],
    ["Carlos Ruiz", 9, 8, 9, 8, 8],
    ["Laura Pérez", 7, 8, 8, 7, 8],
    ["Miguel Torres", 10, 9, 8, 9, 8]
]

print("INFORME DE HORAS SEMANALES")

for recurso in recursos:

    nombre = recurso[0]
    horas = recurso[1:6]

    total, clasificacion = calcular_jornada(horas)

    print(nombre, total, clasificacion)