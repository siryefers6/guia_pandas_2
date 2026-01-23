# Guía de Conocimiento – Pandas

## Objetivo

Construir una base de conocimiento técnica, ejecutable y versionada para dominar pandas mediante problemas reales y ejemplos mínimos reproducibles.

---

## Principios

* Prioriza **problemas**, no APIs.
* Un archivo `.py` = un **caso de uso**.
* Markdown actúa como **índice navegable**.
* Todo ejemplo debe **ejecutar sin errores**.
* Evita duplicar teoría.

---

## Estructura del repositorio

```text
pandas-knowledge/
├── README.md
├── methods.md
├── datasets/
├── examples/
```

---

## Convención de nombres

**Patrón**

```text
<accion>_<contexto>__<metodo>.py
```

**Reglas**

* Usa verbos claros: `filtrar`, `agrupar`, `normalizar`, `unir`.
* El método siempre va **al final**.
* Usa snake_case.

---

## Estructura de un archivo de ejemplo

```python
"""
Objetivo: filtrar filas por múltiples condiciones
Método: DataFrame.loc
Dataset: ventas.csv
"""

import pandas as pd

# carga de datos

# transformación

# resultado
```

---

## methods.md (índice técnico)

```md
| Método | Qué resuelve | Ejemplo |
|-------|--------------|---------|
| `loc` | Filtrar filas/columnas por etiquetas | examples/filtrar_filas_por_condicion__loc.py |
| `groupby` | Agrupar y resumir datos | examples/agrupar_y_resumir_datos__groupby_agg.py |
| `merge` | Unir tablas por clave | examples/unir_tablas_por_clave__merge.py |
```

---

## Flujo de trabajo

1. Define un problema concreto.
2. Implementa el ejemplo mínimo.
3. Ejecuta y valida.
4. Documenta solo con enlace.
5. Commit pequeño.

---

## Convención de commits

```text
feat(pandas): agrupar ventas por cliente con groupby
docs(pandas): enlaza ejemplo groupby en methods.md
```

---

## Criterio de calidad

* No usar `apply` si existe vectorización.
* No iterar filas.
* Tipos explícitos cuando aplique.
* Código legible y comentado.

---

## Regla final

El conocimiento vive en el **código ejecutable**. El Markdown solo apunta.
