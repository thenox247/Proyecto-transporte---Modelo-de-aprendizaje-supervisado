import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


print("CARGANDO DATASET")


df = pd.read_csv("Transporte_rutas.csv")

print("\nPrimeros registros:")
print(df.head())


print("INFORMACIÓN DEL DATASET")

print(df.info())

print("\nEstadísticas:")
print(df.describe())


encoder_origen = LabelEncoder()
encoder_destino = LabelEncoder()
encoder_congestion = LabelEncoder()
encoder_clima = LabelEncoder()

df["Origen"] = encoder_origen.fit_transform(df["Origen"])
df["Destino"] = encoder_destino.fit_transform(df["Destino"])
df["Congestion"] = encoder_congestion.fit_transform(df["Congestion"])
df["Clima"] = encoder_clima.fit_transform(df["Clima"])


X = df[
    [
        "Origen",
        "Destino",
        "Distancia",
        "Congestion",
        "Hora",
        "Clima"
    ]
]

y = df["Tiempo_Viaje"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


print("DIVISIÓN DE DATOS")


print(f"Registros entrenamiento: {len(X_train)}")
print(f"Registros prueba: {len(X_test)}")


print("ENTRENANDO MODELO")


modelo = DecisionTreeRegressor(
    max_depth=5,
    random_state=42
)

modelo.fit(X_train, y_train)

print("Modelo entrenado correctamente.")


predicciones = modelo.predict(X_test)


mae = mean_absolute_error(
    y_test,
    predicciones
)

mse = mean_squared_error(
    y_test,
    predicciones
)

r2 = r2_score(
    y_test,
    predicciones
)

print("RESULTADOS DEL MODELO")

print(f"Error Absoluto Medio (MAE): {mae:.2f}")
print(f"Error Cuadrático Medio (MSE): {mse:.2f}")
print(f"Coeficiente R²: {r2:.4f}")


print("RESULTADOS DE PRUEBA")


resultados = X_test.copy()

resultados["Tiempo_Real"] = y_test.values
resultados["Tiempo_Predicho"] = predicciones


resultados["Origen"] = encoder_origen.inverse_transform(
    resultados["Origen"]
)

resultados["Destino"] = encoder_destino.inverse_transform(
    resultados["Destino"]
)

resultados["Congestion"] = encoder_congestion.inverse_transform(
    resultados["Congestion"]
)

resultados["Clima"] = encoder_clima.inverse_transform(
    resultados["Clima"]
)

print(resultados.head(20))


print("IMPORTANCIA DE VARIABLES")

variables = [
    "Origen",
    "Destino",
    "Distancia",
    "Congestion",
    "Hora",
    "Clima"
]

importancias = modelo.feature_importances_

for variable, importancia in zip(
        variables,
        importancias):

    print(
        f"{variable}: {importancia:.4f}"
    )


print("PREDICCIONES DE EJEMPLO")


casos = [

    ["Terminal", "Hospital", 6, "Media", 8, "Soleado"],

    ["Centro", "Universidad", 5, "Alta", 18, "Lluvia"],

    ["Mercado", "Barrio Sur", 5, "Alta", 17, "Lluvia"],

    ["Biblioteca", "Colegio", 2, "Baja", 11, "Soleado"],

    ["Terminal", "Aeropuerto", 8, "Alta", 18, "Lluvia"]

]

for caso in casos:

    origen = caso[0]
    destino = caso[1]
    distancia = caso[2]
    congestion = caso[3]
    hora = caso[4]
    clima = caso[5]

    nuevo_viaje = pd.DataFrame(
        [[
            encoder_origen.transform(
                [origen]
            )[0],

            encoder_destino.transform(
                [destino]
            )[0],

            distancia,

            encoder_congestion.transform(
                [congestion]
            )[0],

            hora,

            encoder_clima.transform(
                [clima]
            )[0]
        ]],

        columns=[
            "Origen",
            "Destino",
            "Distancia",
            "Congestion",
            "Hora",
            "Clima"
        ]
    )

    tiempo_estimado = modelo.predict(
        nuevo_viaje
    )[0]

    print("\n------------------------------------")
    print(f"Origen: {origen}")
    print(f"Destino: {destino}")
    print(f"Distancia: {distancia}")
    print(f"Congestión: {congestion}")
    print(f"Hora: {hora}")
    print(f"Clima: {clima}")
    print(
        f"Tiempo estimado: "
        f"{tiempo_estimado:.2f} minutos"
    )


print("PROCESO FINALIZADO")
