import json
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from core.warehouse import Warehouse
from core.agent import WarehouseAgent
from evaluation.metrics import summarize_result
from evaluation.benchmark import run_benchmark
from evaluation.test_scenarios import sample_scenarios
from visualization.warehouse_map import draw_warehouse

st.set_page_config(page_title='Warehouse AI', page_icon='📦', layout='wide')
st.title('Warehouse AI | Planificador de rutas')
st.caption('Inteligencia Artificial: Principios y Técnicas · BFS / UCS / A*')
ALGORITHMS = ['BFS', 'UCS', 'A*']
MODES = {'Orden fijo': 'fixed', 'Orden optimizado': 'optimized'}
scenarios = json.loads((Path(__file__).parent / 'data/scenarios.json').read_text(encoding='utf-8'))['scenarios']
options = {s['name']: s['grid'] for s in scenarios}

def default_grid(rows, cols):
    g = [['.'] * cols for _ in range(rows)]
    g[0][0], g[0][-1], g[-1][0], g[-1][-1] = 'D', 'P1', 'P2', 'P3'
    g[1][1] = '#'
    return g

def show_map(w, path=None, state=None, title='Mapa del almacén'):
    fig = draw_warehouse(w, path, title=title, state=state)
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

def grouped_chart(df, metric, category, series):
    table = df.pivot_table(index=category, columns=series, values=metric, aggfunc='mean')
    if table.empty:
        st.info('No hay datos para esta métrica.')
        return
    fig, ax = plt.subplots(figsize=(9, 3.4))
    table.plot.bar(ax=ax, color=['#2563eb', '#0d9488', '#64748b'][:len(table.columns)], width=.75)
    ax.set_ylabel(metric); ax.set_xlabel(''); ax.tick_params(axis='x', rotation=25, labelsize=8)
    ax.spines[['top','right']].set_visible(False); ax.grid(axis='y', alpha=.2)
    ax.legend(title=None, frameon=False); fig.tight_layout()
    st.pyplot(fig, use_container_width=True); plt.close(fig)

with st.sidebar:
    st.header('Centro de control')
    page = st.radio('Módulo', ['Simulación', 'Comparación', 'Evaluación experimental'], key='page')
    st.divider()
    scenario = st.selectbox('Escenario', ['Personalizado'] + list(options))
    if scenario == 'Personalizado':
        rows = st.slider('Filas', 4, 15, 8); cols = st.slider('Columnas', 4, 15, 8)
        base = default_grid(rows, cols)
    else:
        base = options[scenario]; rows, cols = len(base), len(base[0])
    st.caption('D: despacho · P1/P2/P3: productos · #: obstáculo · .: libre')
    if st.button('Restablecer mapa'):
        st.session_state['revision'] = st.session_state.get('revision', 0) + 1
        st.session_state.pop('last_results', None)
    key = f'{scenario}_{rows}_{cols}_{st.session_state.get("revision",0)}'
    st.caption('Movimientos ortogonales, costo unitario y retorno obligatorio.')

if page == 'Evaluación experimental':
    st.session_state['restore_editor'] = True
if page != 'Evaluación experimental':
    if st.session_state.pop('restore_editor', False):
        st.session_state['base_'+key] = st.session_state.get('snapshot_'+key, base)
        st.session_state.pop('editor_'+key, None)
    st.subheader('01 / Entorno y planificación')
    left, right = st.columns([1, 1])
    with left:
        st.markdown('**Editar cuadrícula**')
        frame = pd.DataFrame(st.session_state.get('base_'+key, base), columns=[str(i) for i in range(cols)])
        st.session_state.setdefault('base_'+key, frame.values.tolist())
        edited = st.data_editor(frame, key='editor_'+key, hide_index=False, use_container_width=True,
            column_config={c: st.column_config.SelectboxColumn(c, options=['.', '#', 'D', 'P1', 'P2', 'P3'], required=True) for c in frame.columns})
        grid = edited.fillna('.').astype(str).values.tolist()
        st.session_state['snapshot_'+key] = grid
        try:
            w = Warehouse.from_grid(grid)
            st.success(f'Mapa válido · {rows} × {cols} · {len(w.products)} productos')
        except ValueError as exc:
            w = None; st.error(str(exc))
        if w is None or st.session_state.get('last_grid') != grid:
            st.session_state.pop('last_results', None)
        if st.button('Calcular rutas', type='primary', disabled=w is None, use_container_width=True):
            st.session_state['last_results'] = {a: WarehouseAgent(w,a).solve() for a in ALGORITHMS}
            st.session_state['last_grid'] = grid
            st.session_state['run_id'] = st.session_state.get('run_id',0)+1
    with right:
        if w is not None:
            show_map(w)
            st.caption(f'Despacho: {w.depot} · Obstáculos: {len(w.obstacles)}')
    results = st.session_state.get('last_results')
    if results and w is not None:
        st.divider()
        if page == 'Simulación':
            st.subheader('02 / Simulación del recolector')
            a_col, m_col = st.columns(2)
            algorithm = a_col.selectbox('Algoritmo', ALGORITHMS, index=2)
            mode = m_col.radio('Modalidad', list(MODES), index=1, horizontal=True)
            fixed, opt = results[algorithm]['fixed'], results[algorithm]['optimized']
            route = results[algorithm][MODES[mode]]
            c1,c2,c3 = st.columns(3)
            c1.metric('Orden fijo', fixed['cost'] if fixed['success'] else 'Sin ruta')
            c2.metric('Orden optimizado', opt['cost'] if opt['success'] else 'Sin ruta')
            c3.metric('Ahorro', f"{100*(fixed['cost']-opt['cost'])/fixed['cost']:.1f}%" if fixed['success'] and opt['success'] and fixed['cost'] else '—')
            if route['success']:
                h = route['history']; end = len(h)-1
                sk = f"step_{st.session_state['run_id']}_{algorithm}_{mode}"
                if sk not in st.session_state: st.session_state[sk] = 0
                def move(delta=None, target=None):
                    st.session_state[sk] = target if target is not None else max(0,min(end,st.session_state[sk]+delta))
                mapcol, controls = st.columns([1.2,1])
                with controls:
                    st.markdown('**Secuencia planificada**')
                    st.write('D → ' + ' → '.join(route['order']) + ' → D')
                    b1,b2,b3,b4=st.columns(4)
                    b1.button('Inicio', on_click=move, kwargs={'target':0}); b2.button('Atrás', on_click=move, kwargs={'delta':-1})
                    b3.button('Avanzar', on_click=move, kwargs={'delta':1}); b4.button('Final', on_click=move, kwargs={'target':end})
                    step=st.slider('Paso del agente',0,end,key=sk)
                    state=h[step]; collected=len(w.products)-len(state.pending_products)
                    st.progress(step/end if end else 1.0)
                    st.metric('Productos recogidos',f'{collected}/{len(w.products)}')
                    st.write(f'Posición: {state.position} · Paso {step}/{end}')
                    if step==end: st.success('Objetivo completado: retorno al despacho.')
                    else: st.info('Pendientes: '+(', '.join(sorted(state.pending_products)) or 'ninguno; retorno al despacho'))
                with mapcol: show_map(w,route['path'][:step+1],state,f'{algorithm} · {mode}')
            else: st.warning('No existe una ruta completa para este pedido.')
            st.dataframe(pd.DataFrame([{'Modalidad':label,**summarize_result(results[algorithm][m])} for label,m in MODES.items()]),hide_index=True,use_container_width=True)
        else:
            st.subheader('02 / Comparación de algoritmos')
            df=pd.DataFrame([{'Algoritmo':a,'Modalidad':label,**summarize_result(results[a][m])} for a in ALGORITHMS for label,m in MODES.items()])
            st.dataframe(df,hide_index=True,use_container_width=True)
            metric=st.selectbox('Métrica', ['Movimientos','Nodos expandidos','Tiempo de búsqueda (ms)','Tiempo de planificación (ms)','Llamadas de búsqueda'])
            grouped_chart(df,metric,'Algoritmo','Modalidad')
            st.caption('Los tres algoritmos son óptimos con costos unitarios. Las métricas de esfuerzo incluyen todas las búsquedas de cada modalidad.')
    else: st.info('Configura el entorno y pulsa Calcular rutas para obtener resultados.')
else:
    st.subheader('Evaluación experimental')
    st.write('12 escenarios reproducibles · 3 algoritmos · 2 modalidades · 10 repeticiones por combinación.')
    if st.button('Ejecutar evaluación',type='primary'):
        with st.spinner('Evaluando escenarios...'):
            st.session_state['benchmark_results']=run_benchmark(sample_scenarios())
    if 'benchmark_results' in st.session_state:
        df=st.session_state['benchmark_results']; success=(df['Estado']=='Éxito').sum()
        c1,c2,c3,c4=st.columns(4)
        c1.metric('Escenarios',df['Escenario'].nunique()); c2.metric('Registros',len(df)); c3.metric('Con solución',int(success)); c4.metric('Sin solución',len(df)-int(success))
        f1,f2,f3=st.columns(3)
        scenario_filter=f1.selectbox('Escenario de evaluación',['Todos']+sorted(df['Escenario'].unique()))
        algorithm_filter=f2.selectbox('Algoritmo',['Todos']+ALGORITHMS)
        mode=f3.selectbox('Modalidad',list(MODES),index=1)
        filtered=df[df['Tipo de recorrido']==mode]
        if scenario_filter!='Todos': filtered=filtered[filtered['Escenario']==scenario_filter]
        if algorithm_filter!='Todos': filtered=filtered[filtered['Algoritmo']==algorithm_filter]
        st.dataframe(filtered,hide_index=True,use_container_width=True)
        metric=st.selectbox('Métrica',['Movimientos','Nodos expandidos','Tiempo de búsqueda (ms)','Tiempo de planificación (ms)'])
        grouped_chart(filtered,metric,'Escenario','Algoritmo')
        st.download_button('Descargar CSV completo',df.to_csv(index=False,sep=';',decimal=',').encode('utf-8-sig'),'resultados_evaluacion_almacen.csv','text/csv')
        st.caption('Los casos inalcanzables son intencionales. Los tiempos son medianas de diez repeticiones.')
st.divider()
st.caption('Warehouse AI · Agente basado en objetivos y búsqueda clásica · Sin entrenamiento ML')
