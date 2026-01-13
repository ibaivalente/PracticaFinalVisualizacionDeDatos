import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="La educación en el mundo", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv('./data/dataset.csv') 
    return df

df = load_data()

with st.sidebar:
    st.title("Navegación")
    pagina = st.radio("Ir a:", [
        "Inicio", 
        "Panorama Global", 
        "Educación y Desarrollo", 
        "Brechas Sociales", 
        "Conclusiones"
    ])

COLORES_CONTINENTES = {
'África': '#E63946',
'Asia': '#F1FAEE',
'Europa': '#FFDE21',
'América': '#8A36D2',
'Oceanía': '#008000'
}

if pagina == "Inicio":
    st.title("La educación en el mundo")
    st.header("Práctica final de Visualización de Datos")
    st.image("./recursos/home.jpg")
    
    st.write("""
    ### Resumen:
    Este proyecto tiene como objetivo ofrecer una visión global y comparada del estado de la educación en el mundo, entre los años 2015 y 2021, relacionándola con otras variables de interés como económicas, demográficas o geográficas, con la intención de obtener unas nociones sobre las tendencias educativas a lo largo y ancho del mundo. En muchos casos, vamos a tomar el año 2021 como reflejo de la actualidad, ya que se trata de el año más reciente del que tenemos una cantidad de datos fiable y sin una gran cantidad de valores faltantes para los países.
    
    Este proyecto está estructurado en cuatro apartados:

        1. Panorama global
        2. Educación y desarrollo
        3. Brechas sociales
        4. Conclusiones
             
    Puedes navegar por las páginas mediante el menú de tu izquierda.
             
    *Consejos de navegación*:
             
    1. La mayoría de visualizaciones te permiten seleccionar desplegables, hacer zoom, filtrar, profundizar en los datos, reproducir los animaciones... Haz clic en ellas para desubrir la información a tu gusto
        
    2. Si quieres ver más información acerca de los datos, puedes poner el ratón encima de cada elemento para leer sus etiquetas
        
    3. A veces, las visualizaciones pueden tardar en cargar o pueden aparecer pegadas a un extremo de la pantalla. Para solucionar esto, selecciona alguna otra opción en el desplegable y vuelve al caso que querías explorar para verlo en pantalla completa. Además, puede ocurrir que la página se muestre centrada y sin ocupar todo el ancho de la página. Recomendamos abrir el proyecto en una pantalla grande y recargar la página.

    **Nota metodológica:**

    Para entender las visualizaciones de este proyecto, es vital comprender la **Tasa Bruta de Matriculación**: es el número total de alumnos matriculados en un nivel, independientemente de su edad, expresado como porcentaje de la población en la edad escolar oficial.
             
    Verás países que superan el 100%. Esto no es un error, indica que el país está educando a alumnos que están fuera del rango de edad oficial (normalmente por reingreso tardío o repetición)
    
    **Autor:** Ibai Valente Lavado
    
    **Asignatura**: Visualización de Datos
    
             
    **Máster en Ciencia de datos, UOC**
    """)

elif pagina == "Panorama Global":
    st.header("Panorama global")
    st.write("Esta sección ofrece una visión macroscópica del estado de la educación en el mundo. A través de tres perspectivas complementarias —geográfica, regional y estructural— analizaremos cómo el acceso a la formación varía drásticamente según el nivel educativo y la ubicación. El objetivo es identificar dónde se concentran los mayores esfuerzos de escolarización y dónde persisten las barreras de acceso.")

    # MAPA COROPLÉTICO
    st.markdown("### La geografía mundial del acceso a la educación")
    st.write("Mediante este mapa coroplético podemos ver cómo evolucionan las tasas de matriculación a lo largo de los años y los países, para cada uno de los niveles educativos. La divergencia de color significa que los países con un azul más oscuro tienen tasas mayores, mientras que cuanto más se acerque al amarillo, la tasa será menor.")
    
    variables_edu = [
        'Matriculación primaria (% bruta)',
        'Matriculación secundaria (% bruta)',
        'Matriculación terciaria (% bruta)'
    ]

    var_mapa = st.selectbox('Selecciona nivel educativo:', variables_edu, key="sel_mapa")
    
    df_filtrado = df[df['Variable'] == var_mapa].sort_values('Año')

    fig_mapa = px.choropleth(
        df_filtrado,
        locations="Código País",
        color="Valor",
        hover_name="Nombre País",
        animation_frame="Año",
        title=f"Evolución Global: {var_mapa}",
        color_continuous_scale="YlGnBu",
        range_color=[0, 110],
        projection="natural earth"
    )
    fig_mapa.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>Valor: %{z:.3f}%<extra></extra>"
    )
    fig_mapa.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 1000
    fig_mapa.layout.updatemenus[0].buttons[0].args[1]['transition']['duration'] = 500
    fig_mapa.update_layout(
        height=650,
        margin={"r":0,"t":50,"l":0,"b":0},
        coloraxis_colorbar=dict(title="%")
    )
    # renderizar
    st.plotly_chart(fig_mapa, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        * **Universalidad en primaria:** observamos que en el nivel primario los datos son globalmente altos, lo que refleja un compromiso internacional con la educación básica. La gran mayoría de regiones del mundo, tanto desarrolladas como en vías de desarrollo, tienen valores aceptables de matriculaciones en este nivel. Además, en el rango de tiempo estudiado, incluso los continentes más desfavorecidos han conseguido mejorar sus datos de matriculaciones en primaria.
        * **Embudo educativo:** a medida que avanzamos hacia la educación secundaria y especialmente hacia la terciaria, las diferencias de color se acentúan. Esto revela que las capacidades para retener al alumnado y la posibilidad de ofrecer educación en estos niveles es muy desigual en función del país.
        * **Brecha regional:** África Subsahariana se mantiene como la región con las tasas más bajas en los tres niveles. Por el contrario, en países con ingresos medios y altos, observamos uan mejora progresiva lenta con el paso del tiempo, lo que sugiere que el desarrollo económico es un factor totalmente clave para la expansión de cualquier educación superior.         
        """)

    # GRÁFICO DE BARRAS
    st.markdown("### El acceso a la educación por continentes")
    st.write("En este gráfico de barras podemos ver el valor medio de matriculación, a lo largo de los años y para cada nivel educativo, desglosado por continentes. Cuanto más alta sea la barra, mayores tasas de matriculación tendrá ese continente en ese año y en ese nivel educativo.")

    var_bar = st.selectbox('Selecciona nivel educativo:', variables_edu, key="sel_barras")
    df_cont = df[df['Variable'] == var_bar].groupby(['Continente', 'Año'])['Valor'].mean().reset_index()
    fig_bar = px.bar(
        df_cont, 
        x="Continente", 
        y="Valor", 
        animation_frame="Año", 
        color="Continente",
        color_discrete_map=COLORES_CONTINENTES,
        title=f"Media Regional: {var_bar}",
        range_y=[0, 115], 
        text_auto='.1f'
    )
    fig_bar.update_traces(
        hovertemplate="<b>%{x}</b><br>Media: %{y:.3f}%<extra></extra>"
    )
    fig_bar.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 1000
    fig_bar.layout.updatemenus[0].buttons[0].args[1]['transition']['duration'] = 500
    fig_bar.update_layout(
        xaxis={'categoryorder':'total descending'},
        showlegend=False,
        height=500,
        margin={"t":50, "b":50},
        plot_bgcolor='rgba(0,0,0,0)',
    )
    st.plotly_chart(fig_bar, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        * **Estabilidad y volatilidad**: en primaria las posiciones rotan, indicando un campo de juego más nivelado. Sin embargo, en secundaria y terciaria, el orden es inamovible a lo largo de los años: Europa > América > Asia > Oceanía > África
        * **Brecha en el nivel terciario:** mientras que Europa roza el 65% y América, Asia y Oceanía están en el rango 43-38%, África apenas alcanza el 12%, un tercio que el anterior continente en el ranking.
                 """)
        
    ## TREEMAP
    st.markdown("### Visualizando la urgencia educativa por continentes y países")
    st.write("Mediante este treemap estamos organizando los países por continente, al mismo tiempo que representamos mediante el tamaño de cada recuadro su valor de matriculación para el año 2021. La escala de colores nos dice el porcentaje de matriculación en cada recuadro, siendo los valores verdes más altos y los rojos más bajos. Puedes hacer clic dentro de cada continente para explorarlo y también volver a atrás clicando mundo. Para cada nivel educativo, hemos seleccionado un rango de color diferente para representar mejor la variabilidad interna. Esto nos permite saber qué países están mejor o peor dentro de cada nivel, sin que todos parezcan malos por no llegar a un determiando valor.")

    RANGOS_COLOR_TREEMAP = {
    "Matriculación primaria (% bruta)": [60, 140],
    "Matriculación secundaria (% bruta)": [40, 110],
    "Matriculación terciaria (% bruta)": [0, 90]
    }
    var_tree = st.selectbox('Selecciona nivel educativo:', variables_edu, key="sel_tree")
    df_tree = df[(df["Variable"] == var_tree) & (df["Año"] == 2021)].dropna(subset=["Valor"]).copy()
    rango_dinamico = RANGOS_COLOR_TREEMAP.get(var_tree, [0, 110])
    fig_tree = px.treemap(
        df_tree,
        path=[px.Constant("Mundo"), "Continente", "Nombre País"],
        values="Valor",
        color="Valor",
        color_continuous_scale="RdYlGn",
        range_color=rango_dinamico,
        custom_data=["Continente", "Valor"],
        title=f"<b>Distribución Jerárquica: {var_tree} (2021)</b>"
    )
    fig_tree.update_traces(
        textinfo="label",
        texttemplate="<b>%{label}</b>",
        textfont=dict(size=14),
        hovertemplate="""
        <b>País:</b> %{label}<br>
        <b>Continente:</b> %{customdata[0]}<br>
        <b>Valor:</b> %{customdata[1]:.3f}%<br>
        <extra></extra>
        """
    )
    fig_tree.update_layout(
        margin=dict(t=50, l=10, r=10, b=10),
        height=700,
        template="plotly_white"
    )
    st.plotly_chart(fig_tree, use_container_width=True)
    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        El Treemap nos permite visualizar la desigualdad interna de los continentes.
        Mientras que en el nivel primario vemos una masa amarillenta bastante uniforme que nos indica un éxito global, 
        en secundaria y terciaria los rectángulos rojos y naranjas empiezan a tener mucha peresencia en algunos continentes. Además de los colores, el tamaño de los rectángulos, que representa el valor de tasa, nos
        ayuda a identificar visualmente el peso educativo de cada país dentro de su continente.
        """)

elif pagina == "Educación y Desarrollo":
    st.header("Educación y Desarrollo")
    st.write("Después de haner obtenido una visión global sobre la educación en el mundo, en esta sección vamos a empezar a contextualizar las variables educativas con otros factores. Para empezar, vamos a poner las tasas de matriculación en el contexto económico de los países. Mediante un bubble chart y un scatter plot, vamos a estudiar de qué manera se relaciona la riqueza de cada país con sus variables educativas.")

    # BUBBLE CHART
    st.markdown("### Riqueza y educación terciaria")
    st.write("Mediante este bubble chart podemos relacionar la variable del PIB per cápita, en una escala logarítmica, con las tasas de matriculación en el nivel terciario. Podemos ver esta información a lo largo del rango de años, desglosada por continentes y con un tamaño de burbuja proporcional a la población de cada país. Además, vemos una línea discontinua diagonal que nos muestra el porcentaje de matriculación terciaria que se correspondería con su nivel de PIB per cápita. Por lo tanto, podemos ver qué países se encuentran por encima o por debajo de ese nivel, es decir, cuáles de ellos consiguen unos grandes resultados a pesar de su moderada riqueza y cuáles tienen tasas bajas incluso con rentas muy altas.")
    vars_bubble = [
        'PIB per cápita (US$ actuales)', 
        'Matriculación terciaria (% bruta)', 
        'Población total'
    ]
    df_pivot = df[df['Variable'].isin(vars_bubble)].pivot_table(
        index=['Nombre País', 'Año', 'Continente', 'Régimen político'], 
        columns='Variable', 
        values='Valor'
    ).reset_index()
    df_pivot = df_pivot.dropna(subset=['PIB per cápita (US$ actuales)', 'Matriculación terciaria (% bruta)'])
    x_log = np.log10(df_pivot['PIB per cápita (US$ actuales)'])
    y = df_pivot['Matriculación terciaria (% bruta)']
    coef = np.polyfit(x_log, y, 1)
    pendiente, intercepto = coef
    df_pivot['Matriculacion_esperada'] = pendiente * np.log10(df_pivot['PIB per cápita (US$ actuales)']) + intercepto
    prop_encima = (df_pivot['Matriculación terciaria (% bruta)'] > df_pivot['Matriculacion_esperada']).mean()
    prop_debajo = 1 - prop_encima
    fig_bubble = px.scatter(
        df_pivot, 
        x='PIB per cápita (US$ actuales)', 
        y='Matriculación terciaria (% bruta)',
        animation_frame="Año", 
        animation_group="Nombre País",
        size="Población total", 
        color="Continente",
        color_discrete_map=COLORES_CONTINENTES,
        hover_name="Nombre País", 
        log_x=True,
        size_max=60,
        range_x=[200, 150000],
        range_y=[-5, 120],
        title="<b>Relación: Riqueza vs. Educación Terciaria</b>",
        labels={
            'PIB per cápita (US$ actuales)': 'PIB per cápita (US$ - Escala Log)',
            'Matriculación terciaria (% bruta)': 'Matriculación Terciaria (%)'
        },
        template="plotly_white"
    )
    x_line = np.logspace(np.log10(200), np.log10(150000), 100)
    y_line = pendiente * np.log10(x_line) + intercepto
    linea_tendencia = go.Scatter(
        x=x_line, y=y_line,
        mode="lines",
        line=dict(color="orange", dash="dash"),
        name="Tendencia Esperada",
        showlegend=True
    )
    fig_bubble.add_trace(linea_tendencia)
    for frame in fig_bubble.frames:
        frame.data += (linea_tendencia,)
    fig_bubble.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>PIB: %{x:$,.0f}<br>Matrícula: %{y:.2f}%<extra></extra>"
    )
    fig_bubble.add_annotation(
        x=0.98, y=0.02, xref="paper", yref="paper", align="left",
        text=f"<b>Análisis de eficiencia</b><br>Eficientes: {prop_encima:.1%}<br>Ineficientes: {prop_debajo:.1%}",
        showarrow=False, bgcolor="orange", bordercolor="white"
    )
    fig_bubble.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 1000
    fig_bubble.update_layout(height=700, legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01))
    st.plotly_chart(fig_bubble, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        * **La curva del desarrollo**: la correlación es positiva entre la riqueza per cápita y las tasas de matriculación teriaria. Sin emabrgo, esta relación no es lineal sino logarítmica, ya que los mayores saltos en educación se producen en las primeras etapas de desarrollo económico.
        * **Ineficiencia general:** vemos que más de la mitad de los países tienen tasas de matriculación terciaria más bajas a lo que se les supondría en función de su PIB per cápita. En este grupo encontramos a la gran mayoría de países africanos, mientras que los europeos tienden a tener mayor población en este nivel educativo de lo que se les supondría.
        * **Trampa en las rentas muy altas:** existen países como Catar o Bahréin en este gráfico que, a pesar de tener PIB per cápita muy altos, tienen unos niveles de educación terciaria muy por debajo de lo que se les esperaría. Esto nos indica que este tipo de países ricos no necesariamente lideran solamente por su nivel económico.
        """)

    ## SCATTER PLOT
    st.markdown("### Desempeño de países por cuadrantes")
    st.write("Con este scatter plot vamos a poder clasificar a los países en función de su desempeño. Vamos a crear cuatro cuadrantes con las variables de matriculación terciaria y PIB per cápita. Además, hemos dibujado las líneas donde se coloca la mediana de cada variable para dividir a los países entre eficientes, líderes, en desarrollo y rezagados.")

    vars_cuadrantes = ['PIB per cápita (US$ actuales)', 'Matriculación terciaria (% bruta)']
    df_cuadrantes = df[(df['Variable'].isin(vars_cuadrantes)) & (df['Año'] == 2021)].pivot_table(
    index=['Nombre País', 'Continente', 'Régimen político'],
    columns='Variable',
    values='Valor'
    ).reset_index().dropna()
    mediana_pib = df_cuadrantes['PIB per cápita (US$ actuales)'].median()
    mediana_edu = df_cuadrantes['Matriculación terciaria (% bruta)'].median()
    fig_quad = px.scatter(
    df_cuadrantes,
    x='PIB per cápita (US$ actuales)',
    y='Matriculación terciaria (% bruta)',
    color='Continente',
    color_discrete_map=COLORES_CONTINENTES,
    hover_name='Nombre País',
    log_x=True,
    title=f"<b>Cuadrantes: Riqueza vs. Educación (2021)</b>",
    template='plotly_white',
    labels={
        'PIB per cápita (US$ actuales)': 'PIB per cápita (Escala Log)',
        'Matriculación terciaria (% bruta)': 'Matrícula Terciaria (%)'
        }
    )
    fig_quad.add_hline(y=mediana_edu, line_dash="dot", line_color="gray", annotation_text="Mediana Edu")
    fig_quad.add_vline(x=mediana_pib, line_dash="dot", line_color="gray", annotation_text="Mediana PIB")
    fig_quad.add_annotation(x=np.log10(mediana_pib*5), y=115, text="<b>LÍDERES</b>", showarrow=False, font=dict(color="orange", size=14))
    fig_quad.add_annotation(x=np.log10(mediana_pib/5), y=115, text="<b>EFICIENTES</b>", showarrow=False, font=dict(color="orange", size=14))
    fig_quad.add_annotation(x=np.log10(mediana_pib/5), y=-5, text="<b>EN DESARROLLO</b>", showarrow=False, font=dict(color="orange", size=14))
    fig_quad.add_annotation(x=np.log10(mediana_pib*5), y=-5, text="<b>REZAGADOS</b>", showarrow=False, font=dict(color="orange", size=14))
    paises_destacados = ['Catar', 'Australia', 'Kirguistán', 'Somalia']
    df_dest = df_cuadrantes[df_cuadrantes['Nombre País'].isin(paises_destacados)]
    fig_quad.add_trace(
    go.Scatter(
        x=df_dest['PIB per cápita (US$ actuales)'],
        y=df_dest['Matriculación terciaria (% bruta)'],
        mode='markers+text',
        text=df_dest['Nombre País'],
        textposition='top center',
        marker=dict(size=14, color='orange', symbol='square', line=dict(width=2, color='black')),
        name="Casos de Estudio",
        hoverinfo='skip'
        )
    )
    fig_quad.update_xaxes(range=[np.log10(100), np.log10(1_000_000)])
    fig_quad.update_layout(height=700, showlegend=True)
    st.plotly_chart(fig_quad, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        Las dinámicas de los continentes se repiten en este scatter plot también. Vamos a seleccionar cuatro casos que son muy representativos cada uno de su cuadrante:
        * **Australia, líder:** representa el equilibrio ideal, con alta riqueza y altas tasas de matriculación terciaria.
        * **Kirguistán, eficiente:** nos sorprende por su alta matriculación pese a tener una renta per cápita inferior a la mediana.
        * **Catar, rezagado:** a pesar de tener una riqueza inmensa, la tasa de matriculación terciaria es mucho más baja de lo que cabría esperar.
        * **Somalia, en desarrollo:** enfrenta desafíos críticos en las dos dimensiones.
                 """)
        
elif pagina == "Brechas Sociales":
    st.header("Brechas Sociales")
    st.write("En esta sección vamos a analizar cómo las diferentes brechas sociales que existen en el mundo se traducen en la educación. Para esto, vamos a analizar cómo se comportan variables como el género y el régimen político, y finalmente veremos cómo se correlacionan todas estas variables entre sí.")

    ## SMALL MULTIPLES
    st.markdown("### La brecha de género en la educación")
    st.write("Mediante estos dos gráficos de barras vamos a analizar cómo la brecha de género afecta también a la educación. En primer lugar vamos a usar un gráfico small multiples para ver cómo las tasas de matriculación presentan una brecha en cuanto al género y después también veremos en qué casos hay más matriculaciones en función del nivel educativo, si de hombres o de mujeres.")

    mapping_multiples = {
        'Primaria': {
            'mujeres': 'Matriculación primaria, mujeres (% bruta)',
            'hombres': 'Matriculación primaria, hombres (% bruta)'
        },
        'Secundaria': {
            'mujeres': 'Matriculación secundaria, mujeres (% bruta)',
            'hombres': 'Matriculación secundaria, hombres (% bruta)'
        },
        'Terciaria': {
            'mujeres': 'Matriculación terciaria, mujeres (% bruta)',
            'hombres': 'Matriculación terciaria, hombres (% bruta)'
        }
    }
    año_analisis = 2021
    lista_df = []
    
    for nivel, vars_genero in mapping_multiples.items():
        for genero, col_name in vars_genero.items():
            temp_df = df[(df['Variable'] == col_name) & (df['Año'] == año_analisis)].copy()
            if not temp_df.empty:
                regiones_media = temp_df.groupby('Región')['Valor'].mean().reset_index()
                regiones_media['Género'] = genero
                regiones_media['Nivel Educativo'] = nivel
                lista_df.append(regiones_media)
    if lista_df:
        df_genero = pd.concat(lista_df)
        fig_gen = px.bar(
            df_genero,
            x='Valor',
            y='Región',
            color='Género',
            barmode='group',
            facet_col='Nivel Educativo',
            category_orders={'Nivel Educativo': ['Primaria', 'Secundaria', 'Terciaria']},
            color_discrete_map={'mujeres': '#9467bd', 'hombres': '#17becf'},
            title=f"<b>Matriculación por Género y Región ({año_analisis})</b>",
            labels={'Valor': 'Tasa Bruta (%)', 'Región': ''},
            template='plotly_white'
        )
        fig_gen.update_traces(
            hovertemplate="<b>%{y}</b><br>Género: %{fullData.name}<br>Tasa: %{x:.2f}%<extra></extra>"
        )
        fig_gen.update_layout(
            height=600,
            legend_title_text='Género',
            margin=dict(t=80, l=50, r=50, b=50)
        )
        fig_gen.for_each_annotation(lambda a: a.update(text=f"<b>{a.text.split('=')[-1]}</b>"))
        st.plotly_chart(fig_gen, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        * **Primaria y secundaria:** vemos que hay una paridad casi total en todas las regiones del mundo y con tasas, en general, aceptables.
        * **Tericaria:** observamos una sorpresa en el caso de la educación terciaria ya que en regiones como Europa o América las mujeres superan significativamente a los hombres en la matriculación universitaria.
        * **Brecha de género inversa:** este fenómeno nos sugiere que, una vez superadas las barreras iniciales, las mujeres tienden a permanecer más tiempo en el sistema educativo que los hombres en contextos de ingresos medios y altos.
        """)

    ## BRECHA NETA
    st.markdown("### Analizando la brecha neta de género")
    st.write("Mediante este gráfico vamos a indagar más en el hallazgo que hemos descubierto sobre la brecha inversa de género. En este gráfico de barras, si la barra aparece hacia la derecha, significa que hay más hombres que mujeres matriculadas en ese nivel educativo en esa región del mundo. Por el contrario, si la barra va hacia la izquierda, habrá más mujeres.")

    nivel_brecha = st.selectbox(
    'Selecciona el nivel para analizar la brecha neta:', 
    ['Primaria', 'Secundaria', 'Terciaria'], 
    key='sel_brecha_neta'
    )
    mapping_neta = {
    'Primaria': {
        'm': 'Matriculación primaria, mujeres (% bruta)',
        'h': 'Matriculación primaria, hombres (% bruta)'
    },
    'Secundaria': {
        'm': 'Matriculación secundaria, mujeres (% bruta)',
        'h': 'Matriculación secundaria, hombres (% bruta)'
    },
    'Terciaria': {
        'm': 'Matriculación terciaria, mujeres (% bruta)',
        'h': 'Matriculación terciaria, hombres (% bruta)'
    }
    }
    col_m_neta = mapping_neta[nivel_brecha]['m']
    col_h_neta = mapping_neta[nivel_brecha]['h']
    df_2021_neta = df[df['Año'] == 2021]
    media_m_neta = df_2021_neta[df_2021_neta['Variable'] == col_m_neta].groupby('Región')['Valor'].mean()
    media_h_neta = df_2021_neta[df_2021_neta['Variable'] == col_h_neta].groupby('Región')['Valor'].mean()
    df_neta = (media_h_neta - media_m_neta).reset_index()
    df_neta.columns = ['Región', 'Brecha']
    df_neta['Liderazgo'] = df_neta['Brecha'].apply(lambda x: 'Más Hombres' if x > 0 else 'Más Mujeres')
    fig_div = px.bar(
        df_neta,
        x='Brecha',
        y='Región',
        orientation='h',
        color='Liderazgo',
        color_discrete_map={'Más Hombres': '#17becf', 'Más Mujeres': '#9467bd'},
        title=f"<b>Diferencia Hombres - Mujeres en {nivel_brecha} (2021)</b>",
        category_orders={'Región': sorted(df_neta['Región'].unique())},
        template='plotly_white'
    )
    max_val = max(df_neta['Brecha'].abs().max() + 2, 5)
    fig_div.update_traces(
        hovertemplate="<b>%{y}</b><br>Diferencia: %{x:.3f} p.p.<extra></extra>"
    )
    fig_div.update_layout(
        xaxis=dict(
            title=" Más Mujeres | Más Hombres",
            range=[-max_val, max_val],
            zeroline=True,
            zerolinewidth=3,
            zerolinecolor='Black'
        ),
        yaxis_title="",
        height=500,
        margin=dict(l=50, r=50)
    )
    st.plotly_chart(fig_div, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        Mientras que el anterior gráfico nos mostraba la magnitud real de la brecha, este nos da la brecha neta. Podemos ver que a medida que avanza el nivel educativo, las mujeres predominan en todas las regiones del mundo.
        """)

    ## BOXPLOT
    st.markdown("### Consecuencias del régimen político")
    st.write("Mediante estos tres box plots vamos a poder analizar el impacto que tiene el régimen político en diferentes áreas como la economía, la digitalización o la educación. Concretamente, vamos a comparar las distribuciones de los países con diferentes régimenes políticos en función de su porcentaje del PIB invertido en educación, su porcentaje de población usando internet y su tasa bruta de matriculación terciaria. Es importante entender que cada variable se representa en su magnitud propia, por lo que no podemos comparar alturas y debemos examinar el eje Y en los tres casos de manera independiente.")

    vars_boxplot = [
        'Gasto público en educación (% del PIB)',
        'Matriculación terciaria (% bruta)',
        'Uso de Internet (% de la población)'
    ]
    df_box = df[(df['Año'] == 2021) & (df['Variable'].isin(vars_boxplot))].copy()
    mask_gasto_error = (df_box['Variable'] == 'Gasto público en educación (% del PIB)') & (df_box['Valor'] > 20)
    df_box = df_box[~mask_gasto_error]
    orden_regimen = ['Democracia liberal', 'Democracia electoral', 'Autocracia electoral', 'Autocracia cerrada']
    fig_box = px.box(
    df_box,
    x='Régimen político',
    y='Valor',
    color='Régimen político',
    facet_col='Variable',
    category_orders={'Régimen político': orden_regimen},
    color_discrete_sequence=['#2D6A4F', '#74C69D', '#FF8C00', '#D00000'],
    points="all", 
    hover_name='Nombre País',
    title=f"<b>Distribución por Régimen Político (2021)</b>",
    template='plotly_white'
    )
    fig_box.update_layout(
    showlegend=False,
    height=600,
    margin=dict(t=100, b=100, l=60, r=40)
    )
    fig_box.for_each_annotation(lambda a: a.update(text=f"<b>{a.text.split('=')[-1]}</b>"))
    fig_box.update_yaxes(matches=None, showticklabels=True)
    st.plotly_chart(fig_box, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        * **Consistencia democrática:** las democracias liberales no solo tienen medianas más altas en matriculación e internet, sino que sus cajas son, por lo general, más compactas. Esto indica que ofrecen resultados más predecibles y universales.
        * **Dispersión autocrática:** las autocracias presentan una dispersión mucho mayor con cajas y bigotes más largos. Esto sugiere que en estos regímenes, el éxito educativo depende más de otros factores como la riqueza de los recursos, que de una política de estado uniforme.
        * **Paradoja en el gasto:** el gasto en educación como % del PIB no siempre es mayor en las democracias. Hay autocracias que invierten porcentajes similares, pero no logran transformarlos en las mismas tasas de matriculación terciaria, lo que podría indicar ineficiencias sistémicas, como hemos visto anteriormente.
        """)
    
    ## HEATMAP
    st.markdown("### Correlacionando diferentes ámbitos")
    st.write("Mediante este heatmap vamos a poner en relación varias variables de distintos ámbitos como educativos, económicos, demográficos, de desigualdad, etc. En este mapa de calor, las variables con una correlación más grande tienen un círculo más grande. Además, las correlaciones más positivas tienden a ser más rojas y las más negativas más azules.")

    vars_corr = [
        'PIB per cápita (US$ actuales)',
        'Gasto público en educación (% del PIB)',
        'Índice de Gini',
        'Pobreza extrema (3.00$/día)',
        'Población urbana (% del total)',
        'Uso de Internet (% de la población)',
        'Matriculación primaria (% bruta)',
        'Matriculación secundaria (% bruta)',
        'Matriculación terciaria (% bruta)'
    ]
    df_pivot_corr = df[(df['Año'] == 2021) & (df['Variable'].isin(vars_corr))].pivot_table(
    index='Nombre País', columns='Variable', values='Valor'
    ).reset_index()
    if 'Gasto público en educación (% del PIB)' in df_pivot_corr.columns:
        df_pivot_corr = df_pivot_corr[df_pivot_corr['Gasto público en educación (% del PIB)'] <= 20]
    corr_matrix = df_pivot_corr[vars_corr].corr()
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    df_mask = corr_matrix.mask(mask)
    x_vars, y_vars, values, marker_sizes = [], [], [], []
    for i, row in enumerate(df_mask.index):
        for j, col in enumerate(df_mask.columns):
            val = df_mask.iloc[i, j]
            if pd.notnull(val):
                x_vars.append(col)
                y_vars.append(row)
                values.append(val)
                size = 5 + (np.sqrt(abs(val)) * 60) 
                marker_sizes.append(size)
    fig_heat = go.Figure(data=go.Scatter(
        x=x_vars,
        y=y_vars,
        mode='markers+text',
        marker=dict(
            size=marker_sizes,
            color=values,
            colorscale='RdBu',
            showscale=True,
            reversescale=True,
            colorbar=dict(title="Pearson", x=1.1),
            line=dict(width=1, color='white')
        ),
        text=[f"{v:.2f}" if abs(v) > 0.1 else "" for v in values],
        textposition="middle center",
        textfont=dict(color='white', size=9),
        hoverinfo='text',
        hovertext=[f"Variables: {x} vs {y}<br>Coeficiente: {v:.4f}" for x, y, v in zip(x_vars, y_vars, values)]
    ))
    fig_heat.update_layout(
        title="<b>Matriz de Interdependencias Socio-Educativas (2021)</b>",
        xaxis=dict(side='bottom', gridcolor='rgba(0,0,0,0)', tickangle=45),
        yaxis=dict(autorange='reversed', gridcolor='rgba(0,0,0,0)'),
        plot_bgcolor=None,
        height=800,
        margin=dict(l=150, r=100, t=100, b=100)
    )
    st.plotly_chart(fig_heat, use_container_width=True)

    with st.expander("Ver el análisis de los resultados:"):
        st.write("""
        * **El eje del desarrollo:** vemos una fuerte correlación positiva entre uso de internet, población urbana y matriculación terciaria. Esto sugiere que la educación superior es un fenómeno profundamente ligado a la infraestructura tecnológica y urbana.
        * **Anclajes de la pobreza:** la pobreza extrema nos muestra una alta correlación con el índice de Gini, que mide la igualdad de las sociedades. En los países más desiguales hay una mayor tendencia a vivir una situación de pobreza extrema. También nos muestra correlaciones negativas medias con las matriculaciones secundarias y terciarias, lo que es un recordatorio visual de que la falta de recursos básicos es una gran barrera para la formación superior.
        * **La debiliad del gasto público:** vemos que la variable del porcentaje del PIB invertido en educación, abajo la segunda por la izquierda, tiene círculos muy pequeños con todas las variables. Esto refuerza nuestra hipótesis: la cantidad invertida no garantiza resultados si no hay un entorno económico o tecnológico completo que lo acompañe.
        """)

elif pagina == "Conclusiones":
    st.header("Conclusiones")
    st.write("Después de analizar estos datos globales sobre educación entre los años 2015 y 2021, hemos extraído algunas conclusiones que definen la relación entre el desarrollo y la educación:")

    st.subheader("La riqueza facilita mucho pero no garantiza")
    st.write("""
    El aumento del PIB per cápita dispara la escolarización 
    en países en desarrollo, pero llega a un punto de saturación en economías avanzadas. 
    La riqueza de los países permite construir infraestructura y proveer un sistema educativo de garantías, pero es la eficiencia sistémica la que asegura que existan valores de matriculación altos.
    """)
    
    st.subheader("Brecha de género inversa en la educación")
    st.success("""
    Hemos visto un hallazgo interesante y que suele ser contraintuitivo. Las mujeres no solo han alcanzado la paridad en primaria y secundaria, 
    sino que lideran la educación terciaria en casi todas las regiones del mundo, excepto África Subsahariana donde los valores son muy bajos en ambos casos. 
    Este fenómeno de brecha inversa sugiere un cambio de paradigma social donde la mujer ve en 
    la educación superior una vía de ascenso profesional, mientras que los hombres tienden a salir del sistema educativo mucho antes y no llegan a niveles altos.
    """)

    st.subheader("Estabilidad democrática contra volatilidad autocrática")
    st.warning("""
    Las democracias liberales presentan los resultados más consistentes y universales en la mayoría de variables estudiadas. 
    Por el contrario, las autocracias muestran una enorme dispersión, ya que mientras algunas logran 
    resultados notables, otras se quedan rezagadas pese a tener niveles de inversión similares. 
    La transparencia y la libertad parecen ser catalizadores de la infraestructura digital y en general de la digitalización.
    """)

    st.subheader("Acceso a internet como nueva herramienta educativa")
    st.write("""
    La correlación entre el uso de internet y la educación secundaria y terciaria es, en muchos casos, 
    más fuerte que la que tiene con el propio gasto público. En el mundo actual, el acceso a internet se ha 
    convertido en uno de los pilares de la formación superior.
    """)

    st.markdown("""
    ## **Reflexión final:** 
    
    Para cerrar la brecha educativa global, ha quedado demostrado que no basta con aumentar el 
    gasto público. Se requiere una combinación de crecimiento económico estable, políticas 
    de equidad de género, una apuesta decidida por la infraestructura digital y urbana y, en general, un entorno propicio para poder proveer 
    de un sistema con garantías a la población y mantener a los estudiantes en el
    sistema educativo sin no perderlos a medida que aumenta el nivel.
    """)
