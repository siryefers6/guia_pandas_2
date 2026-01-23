"""
Objetivo: analizar la estructura del dataset y los tipos de datos
Método: DataFrame.info
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos
df = pd.read_csv("ventas.csv")

# transformación
estructura = df.info()

# resultado
print(estructura)

"""output
<class 'pandas.DataFrame'>
RangeIndex: 10 entries, 0 to 9
Data columns (total 6 columns):
 #   Column       Non-Null Count  Dtype
---  ------       --------------  -----
 0   fecha        10 non-null     str  
 1   producto_id  10 non-null     int64
 2   producto     10 non-null     str  
 3   precio       10 non-null     int64
 4   stock        10 non-null     int64
 5   ventas       10 non-null     int64
dtypes: int64(4), str(2)
memory usage: 612.0 bytes
None
"""