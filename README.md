
<div align="center">

# WAREHOUSE AI

### Agente Inteligente para la Optimización de Rutas en un Almacén

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![AI](https://img.shields.io/badge/Artificial_Intelligence-059669?style=for-the-badge)

**Inteligencia Artificial · Búsqueda heurística · Optimización logística**

Proyecto académico de Ingeniería de Sistemas e Inteligencia Artificial.

Curso:

    - Inteligencia Artificial Principios y Tecnicas.

Docente: 

    - Sagastegui Chigne Teobaldo

Alumno: 

    - Paredes Cajo Jeffry

Universidad Privada Antenor Orrego — UPAO | 2026


</div>

---

## Descripción

Warehouse AI es un sistema inteligente que simula y optimiza
el desplazamiento de un agente recolector dentro de un almacén
representado mediante una cuadrícula bidimensional.

El sistema utiliza algoritmos de búsqueda informada y no
informada para determinar rutas óptimas, evitar obstáculos,
recolectar productos y retornar al punto de despacho.

Permite comparar el rendimiento de BFS, UCS y A* mediante
indicadores de eficiencia y escenarios experimentales
reproducibles.

## Objetivos

- Implementar un agente inteligente basado en objetivos.
- Determinar caminos óptimos dentro del almacén.
- Optimizar el orden de recolección de productos.
- Minimizar los desplazamientos del agente.
- Comparar algoritmos de búsqueda.
- Evaluar experimentalmente el rendimiento del sistema.

## Características principales

- Configuración personalizada del almacén.
- Escenarios predefinidos.
- Representación gráfica de obstáculos y productos.
- Planificación automática de rutas.
- Optimización del orden de recolección.
- Simulación del desplazamiento del agente.
- Comparación de BFS, UCS y A*.
- Detección de destinos inalcanzables.
- Dashboard de indicadores de rendimiento.
- Evaluación experimental de 12 escenarios.
- Exportación de resultados en formato CSV.

## Fundamentos de Inteligencia Artificial

El proyecto se fundamenta en técnicas de inteligencia
artificial clásica mediante búsqueda en espacios de estados.

### Algoritmos implementados

| Algoritmo | Tipo de búsqueda | Estrategia |
|---|---|---|
| BFS | No informada | Búsqueda por amplitud |
| UCS | No informada | Menor costo acumulado |
| A* | Informada | Costo acumulado y heurística Manhattan |

### Función de evaluación de A*

$$
f(n)=g(n)+h(n)
$$

Donde:

- g(n): costo acumulado desde el origen.
- h(n): costo estimado hasta el destino.
- f(n): costo total estimado.

### Distancia Manhattan

$$
h(n)=|x_n-x_d|+|y_n-y_d|
$$

La heurística Manhattan es admisible bajo las condiciones
de movimiento ortogonal y costo unitario del entorno.

### Modelo PEAS

| Componente | Descripción |
|---|---|
| Performance | Minimizar movimientos y esfuerzo de búsqueda |
| Environment | Almacén bidimensional |
| Actuators | Desplazamiento y recolección |
| Sensors | Posición, obstáculos y productos pendientes |

### Características del entorno

- Totalmente observable.
- Determinista.
- Estático.
- Discreto.
- Secuencial.
- Agente único.

## Arquitectura del sistema

```mermaid
flowchart TD
    A[Interfaz Streamlit] --> B[Representación del almacén]
    B --> C[Agente inteligente]
    C --> D[Optimizador de rutas]
    D --> E[BFS]
    D --> F[UCS]
    D --> G[A*]
    E --> H[Caminos mínimos]
    F --> H
    G --> H
    H --> I[Plan de recolección]
    I --> J[Simulación del agente]
    J --> K[Resultados y métricas]
    K --> L[Dashboard]
```

## Estructura del proyecto

```text
agente-rutas-almacen/
├── .streamlit/
│   └── config.toml
├── core/
│   ├── warehouse.py
│   ├── agent.py
│   ├── search_common.py
│   ├── bfs.py
│   ├── ucs.py
│   ├── astar.py
│   └── optimizer.py
├── visualization/
│   ├── warehouse_map.py
│   └── charts.py
├── evaluation/
│   ├── metrics.py
│   ├── benchmark.py
│   └── test_scenarios.py
├── data/
│   └── scenarios.json
├── tests/
├── .gitignore
├── app.py
├── requirements.txt
└── README.md
```

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Motor de inteligencia artificial |
| Streamlit | Interfaz web interactiva |
| Matplotlib | Visualización de rutas |
| Pandas | Procesamiento de resultados |
| Unittest | Pruebas unitarias |
| Git y GitHub | Control de versiones |

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/JParedesCajo/agente-rutas-almacen.git
cd agente-rutas-almacen
```

### 2. Crear el entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux y macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

### 5. Ejecutar la aplicación

```bash
python -m streamlit run app.py
```

Acceder a:

http://localhost:8501

## Manual de uso

### Configuración del almacén

| Símbolo | Significado |
|---|---|
| D | Punto de despacho |
| P1 | Producto 1 |
| P2 | Producto 2 |
| P3 | Producto 3 |
| # | Obstáculo |
| . | Celda transitable |

El almacén debe contener exactamente un despacho y entre
uno y tres productos con identificadores únicos.

### Flujo de funcionamiento

1. Seleccionar o configurar un escenario.
2. Establecer productos y obstáculos.
3. Calcular las rutas.
4. Seleccionar el algoritmo de búsqueda.
5. Simular el desplazamiento del agente.
6. Comparar el orden convencional y optimizado.
7. Analizar los indicadores de rendimiento.
8. Ejecutar la evaluación experimental.
9. Exportar los resultados.

## Optimización de rutas

El sistema calcula caminos mínimos entre el despacho y
las ubicaciones de los productos.

Posteriormente, evalúa las posibles permutaciones del
orden de recolección y selecciona aquella que presenta
el menor costo total, incluyendo el retorno al despacho.

La reutilización de caminos mínimos permite reducir
las búsquedas redundantes.

### Ejemplo ilustrativo

| Indicador | Convencional | Optimizado |
|---|---|---|
| Secuencia | P1 → P2 → P3 | P1 → P3 → P2 |
| Movimientos | 42 | 28 |
| Productos recolectados | 3 | 3 |
| Retorno al despacho | Sí | Sí |

**Reducción del recorrido: 33.33 %**

Ejemplo correspondiente a un almacén de 8 × 8 con
despacho y productos ubicados en las cuatro esquinas.

## Evaluación experimental

La evaluación utiliza escenarios reproducibles almacenados
en `data/scenarios.json`.

| Parámetro | Cantidad |
|---|---:|
| Escenarios | 12 |
| Algoritmos | 3 |
| Modalidades | 2 |
| Repeticiones | 10 |
| Evaluaciones de recorrido | 720 |
| Registros consolidados | 72 |

### Métricas

- Movimientos totales.
- Nodos expandidos.
- Tiempo de búsqueda.
- Tiempo de planificación.
- Cantidad de llamadas de búsqueda.
- Porcentaje de reducción del recorrido.
- Detección de rutas inalcanzables.

Los tiempos se reportan mediante la mediana de diez
repeticiones para reducir la influencia de valores extremos.

Las métricas de búsqueda incluyen el esfuerzo completo
de planificación de cada modalidad.

### Resultados observados

En la evaluación de los doce escenarios se obtuvieron:

| Resultado | Cantidad |
|---|---:|
| Recorridos con solución | 66 |
| Recorridos sin solución | 6 |

Los casos sin solución pertenecen al escenario diseñado
intencionalmente para comprobar destinos inalcanzables.

## Pruebas unitarias

Ejecutar:

```bash
python -m unittest discover -s tests -v
```

Las pruebas comprueban:

- Funcionamiento de BFS, UCS y A*.
- Optimalidad de los caminos.
- Validación del almacén.
- Restricciones de movimiento.
- Cumplimiento del objetivo del agente.
- Optimización del orden de recolección.
- Detección de destinos inalcanzables.

## Metodología

El proyecto utiliza inteligencia artificial clásica,
por lo que no requiere entrenamiento de modelos de
Machine Learning o Deep Learning.

Los datos utilizados corresponden a escenarios de
simulación y evaluación experimental, no a conjuntos
de entrenamiento.

## Alcance y limitaciones

- Almacén bidimensional.
- Obstáculos estáticos.
- Movimientos ortogonales.
- Costo unitario por movimiento.
- Entre uno y tres productos por pedido.
- Un único agente recolector.
- Sin interacción con dispositivos físicos.

## Demostración en línea

Warehouse AI se encuentra desplegado en Streamlit Community Cloud.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://warehouse-ai-upao.streamlit.app/)

La aplicación permite ejecutar el sistema de inteligencia
artificial directamente desde un navegador, sin necesidad
de instalar Python ni dependencias adicionales.


## Mejoras futuras

- Incorporación de costos variables.
- Obstáculos dinámicos.
- Coordinación de múltiples agentes.
- Ampliación de la cantidad de productos.
- Algoritmos de optimización para pedidos de gran escala.
- Integración con sistemas de gestión de almacenes.

## Información académica

| Campo | Información |
|---|---|
| Universidad | Universidad Privada Antenor Orrego |
| Carrera | Ingeniería de Sistemas e Inteligencia Artificial |
| Curso | Inteligencia Artificial: Principios y Técnicas |
| Proyecto | Warehouse AI |
| Año | 2026 |

---

<div align="center">

**WAREHOUSE AI**

Intelligent Search & Warehouse Route Optimization

Desarrollado con Python e Inteligencia Artificial.

</div>
