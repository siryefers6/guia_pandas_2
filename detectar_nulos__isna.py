"""
Objetivo: detectar valores nulos en el dataset
Método: DataFrame.isna
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
nulos = df.isna()

# resultado
print(nulos)

"""output
   fecha  producto_id  producto  precio  stock  ventas
0  False        False     False   False  False   False
1  False        False     False   False  False   False
2  False        False     False   False  False   False
3  False        False     False   False  False   False
4  False        False     False   False  False   False
5  False        False     False   False  False   False
6  False        False     False   False  False   False
7  False        False     False   False  False   False
8  False        False     False   False  False   False
9  False        False     False   False  False   False
"""
