"""
Objetivo: filtrar filas por múltiples condiciones usando etiquetas
Método: DataFrame.loc
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
filtrado = df.loc[
    (df["precio"] > 100) &
    (df["stock"] >= 5)
]

# resultado
print(filtrado)

"""output
        fecha  producto_id producto  precio  stock  ventas
2  2024-01-03            2        B     150      5     750
4  2024-01-05            3        C     200      7    1400
5  2024-01-06            3        C     200      6    1200
7  2024-01-08            2        B     150      6     900
8  2024-01-09            3        C     200      5    1000
"""
