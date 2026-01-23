"""
Objetivo: obtener estadísticas descriptivas de las columnas numéricas
Método: DataFrame.describe
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
resumen = df.describe()

# resultado
print(resumen)

"""output
       producto_id      precio      stock       ventas
count    10.000000   10.000000  10.000000    10.000000
mean      1.900000  145.000000   5.600000   810.000000
std       0.875595   43.779752   2.366432   373.273805
min       1.000000  100.000000   2.000000   200.000000
25%       1.000000  100.000000   4.250000   525.000000
50%       2.000000  150.000000   5.500000   850.000000
75%       2.750000  187.500000   6.750000  1000.000000
max       3.000000  200.000000  10.000000  1400.000000
"""
