"""
Objetivo: seleccionar filas y columnas por posición
Método: DataFrame.iloc
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
# filas 0 a 4, columnas 1 a 3 (excluyente)
seleccion = df.iloc[0:5, 1:4]

# resultado
print(seleccion)

"""output
   producto_id producto  precio
0            1        A     100
1            1        A     100
2            2        B     150
3            2        B     150
4            3        C     200
"""
