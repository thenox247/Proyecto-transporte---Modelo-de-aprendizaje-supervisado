
import pandas as pd
import random


rutas = [
    ("Terminal", "Centro", 4, 8),
    ("Terminal", "Hospital", 6, 12),
    ("Terminal", "Aeropuerto", 8, 15),
    ("Terminal", "Barrio Sur", 7, 14),
    ("Centro", "Universidad", 5, 10),
    ("Centro", "Estadio", 3, 6),
    ("Centro", "Mercado", 2, 4),
    ("Centro", "Biblioteca", 4, 7),
    ("Hospital", "Estadio", 2, 4),
    ("Hospital", "Barrio Norte", 4, 8),
    ("Estadio", "Universidad", 4, 7),
    ("Estadio", "Parque Central", 2, 5),
    ("Universidad", "Biblioteca", 2, 3),
    ("Universidad", "Colegio", 3, 5),
    ("Mercado", "Parque Central", 3, 6),
    ("Mercado", "Barrio Sur", 5, 12),
    ("Biblioteca", "Colegio", 2, 4),
    ("Colegio", "Barrio Norte", 4, 8),
    ("Parque Central", "Barrio Sur", 2, 5),
    ("Barrio Norte", "Aeropuerto", 5, 10)
]

datos = []

for i in range(300):

    origen, destino, distancia, tiempo_base = random.choice(rutas)

    congestion = random.choice([
        "Baja",
        "Media",
        "Alta"
    ])

    clima = random.choice([
        "Soleado",
        "Nublado",
        "Lluvia"
    ])

    hora = random.randint(5,22)

    tiempo = tiempo_base


    if congestion == "Media":
        tiempo += 3

    elif congestion == "Alta":
        tiempo += 6

    # clima

    if clima == "Lluvia":
        tiempo += 4

    elif clima == "Nublado":
        tiempo += 1

    # Horas pico

    if 6 <= hora <= 8:
        tiempo += 2

    if 17 <= hora <= 19:
        tiempo += 3

    datos.append([
        origen,
        destino,
        distancia,
        congestion,
        hora,
        clima,
        tiempo
    ])

df = pd.DataFrame(
    datos,
    columns=[
        "Origen",
        "Destino",
        "Distancia",
        "Congestion",
        "Hora",
        "Clima",
        "Tiempo_Viaje"
    ]
)

df.to_csv(
    "Transporte_rutas.csv",
    index=False
)

print(df.head())
print("\nDataset generado correctamente.")