# Agente Inteligente para la Optimización de Rutas en un Almacén

Aplicación interactiva que representa un almacén como una cuadrícula. El agente recoge de 1 a 3 productos, evita obstáculos y regresa al despacho.

## Tecnologías
- Python
- Streamlit
- Matplotlib
- Pandas

## Algoritmos
- BFS (Breadth-First Search)
- UCS (Uniform Cost Search)
- A* con heurística Manhattan

## Instalación en Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Ejecutar

```powershell
streamlit run app.py
```

## Pruebas

```powershell
python -m unittest discover -s tests -v
```

## Editar el almacén
En la tabla de la aplicación utiliza:
- `D`: despacho (exactamente uno)
- `P1`, `P2`, `P3`: productos (de uno a tres)
- `#`: obstáculo
- `.`: celda libre

Los identificadores de productos deben ser únicos y no pueden compartir celda.

## Metodología
Este proyecto utiliza búsqueda clásica en espacios de estados. No entrena un modelo de Machine Learning, por lo que `data/scenarios.json` y los mapas configurados en la interfaz son escenarios de evaluación, no datos de entrenamiento.

Los movimientos son arriba, abajo, izquierda y derecha, con costo unitario. A* utiliza la distancia Manhattan, admisible para este entorno.

## Despliegue
Publica el repositorio en GitHub y conecta el repositorio en Streamlit Community Cloud. Archivo principal: `app.py`.

## Planificación y evaluación
El agente basado en objetivos mantiene su posición y los productos pendientes. La ejecución simulada verifica cada movimiento, recoge los productos en el orden planificado y exige volver al despacho. Pasar por un producto fuera del orden previsto no equivale a recogerlo.

El orden fijo y el optimizado se calculan de forma independiente. El optimizado precalcula los caminos mínimos entre pares de ubicaciones y examina todas las permutaciones. La simetría se aprovecha porque los movimientos son ortogonales con costo unitario. Las métricas contabilizan todas las búsquedas de cada modalidad, incluso las fallidas. Los tiempos de planificación incluyen la selección del orden, pero no la ejecución simulada ni el renderizado. El benchmark usa la mediana de diez repeticiones y los doce escenarios del JSON.
