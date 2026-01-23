"""
Objetivo: seleccionar una o varias columnas del dataset
Método: DataFrame[[]]
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
columnas_seleccionadas = df[["producto", "precio", "ventas"]]

# resultado
print(columnas_seleccionadas)

"""output
  producto  precio  ventas
0        A     100    1000
1        A     100     800
2        B     150     750
3        B     150     450
4        C     200    1400
5        C     200    1200
6        A     100     400
7        B     150     900
8        C     200    1000
9        A     100     200
"""
