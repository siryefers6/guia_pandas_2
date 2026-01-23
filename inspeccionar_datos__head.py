"""
Objetivo: inspeccionar los primeros registros del dataset
Método: DataFrame.head
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
vista_inicial = df.head()

# resultado
print(vista_inicial)

"""output
        fecha  producto_id producto  precio  stock  ventas
0  2024-01-01            1        A     100     10    1000
1  2024-01-02            1        A     100      8     800
2  2024-01-03            2        B     150      5     750
3  2024-01-04            2        B     150      3     450
4  2024-01-05            3        C     200      7    1400
"""