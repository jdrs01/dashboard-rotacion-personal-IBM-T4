
# ============================================================
# TAREA 4 - DASHBOARD INTERACTIVO IBM HR ANALYTICS
# Estudiante: Juan Diego Rivadeneira Santacruz
# Grupo: 4
# Curso: Programación para el análisis de datos
# ============================================================


# 1. Importación de librerías

# Streamlit permite construir la interfaz interactiva del dashboard.
import streamlit as st

# Pandas facilita la lectura y manipulación del conjunto de datos.
import pandas as pd

# Matplotlib y Seaborn se utilizan para construir las visualizaciones.
import matplotlib.pyplot as plt
import seaborn as sns

# SciPy permite realizar los procedimientos estadísticos
# que se utilizarán en la sección de validación estadística.
from scipy import stats


# 2. Configuración general de la aplicación

# Se define el título de la pestaña del navegador y se utiliza
# una distribución amplia para aprovechar mejor el espacio disponible.
st.set_page_config(
    page_title="Dashboard IBM HR Analytics",
    layout="wide"
)


# 3. Presentación del dashboard

# Se presenta el tema principal del análisis para que el usuario
# identifique fácilmente el propósito de la aplicación.
st.title("Análisis de rotación del personal")

st.markdown("""
Este dashboard presenta los resultados del análisis exploratorio
realizado sobre el conjunto de datos IBM HR Analytics Employee
Attrition & Performance, trabajado previamente en la Tarea 3.
""")


# 4. Función para cargar el conjunto de datos

@st.cache_data
def cargar_datos():
    # Se lee el archivo CSV almacenado en la carpeta del proyecto.
    # La función cacheada evita repetir la lectura del archivo
    # cada vez que el usuario interactúa con los filtros del dashboard.
    bibm = pd.read_csv(
        "DD_WA_Fn-UseC_-HR-Employee-Attrition.csv"
    )

    return bibm


# 5. Carga de los datos

# Se ejecuta la función y se almacena el conjunto de datos
# en bibm, conservando el nombre utilizado en el notebook anterior.
bibm = cargar_datos()



# 6. Filtros interactivos del dashboard

st.sidebar.header("Filtros de consulta")

# Se obtiene la lista de departamentos disponibles para que
# el usuario pueda seleccionar uno o consultar todos.
departamentos = ["Todos"] + sorted(bibm["Department"].unique().tolist())

departamento_seleccionado = st.sidebar.selectbox(
    "Seleccionar departamento",
    options=departamentos
)

# Se establecen los límites del filtro numérico a partir
# de los valores mínimo y máximo de MonthlyIncome.
ingreso_minimo = int(bibm["MonthlyIncome"].min())
ingreso_maximo = int(bibm["MonthlyIncome"].max())

rango_ingresos = st.sidebar.slider(
    "Rango de ingreso mensual",
    min_value=ingreso_minimo,
    max_value=ingreso_maximo,
    value=(ingreso_minimo, ingreso_maximo)
)


# 7. Aplicación de los filtros

# Se crea una copia del conjunto de datos original para
# aplicar las condiciones sin modificar bibm.
dff = bibm.copy()

if departamento_seleccionado != "Todos":
    dff = dff[
        dff["Department"] == departamento_seleccionado
    ]

dff = dff[
    (dff["MonthlyIncome"] >= rango_ingresos[0]) &
    (dff["MonthlyIncome"] <= rango_ingresos[1])
]

# 8. Organización del dashboard en las cuatro secciones solicitadas

tab1, tab2, tab3, tab4 = st.tabs([
    "Exploración de datos",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos"
])

with tab1:
    # 8. Resumen de la información filtrada

    st.subheader("Resumen de los datos seleccionados")

    if not dff.empty:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                label="Registros seleccionados",
                value=len(dff)
            )

        with col2:
            st.metric(
                label="Ingreso mensual promedio",
                value=f"${dff['MonthlyIncome'].mean():,.2f}"
            )

        with col3:
            st.metric(
                label="Desviación estándar del ingreso",
                value=f"${dff['MonthlyIncome'].std():,.2f}"
            )

        # Se presenta la tabla con los registros que cumplen
        # las condiciones seleccionadas en la barra lateral.
        st.write("Registros correspondientes a los filtros aplicados:")
        st.dataframe(dff)

    else:
        st.warning("No se encontraron registros con los filtros seleccionados.")

with tab2:
    # 9. Distribución de empleados por departamento

    st.subheader("Distribución de empleados por departamento")

    if not dff.empty:

        # Se cuentan los empleados de cada departamento utilizando
        # el DataFrame filtrado para mantener la interacción del dashboard.
        frecuencia_departamentos = dff["Department"].value_counts()

        # Se asignan los mismos colores utilizados en la Tarea 3,
        # conservando la identidad visual de las representaciones anteriores.
        colores_barras = ["#22616A", "#D9A04F", "#806A9B"]

        # Se configura el tamaño de la figura siguiendo el formato original.
        fig, ax = plt.subplots(figsize=(10, 5))

        # Se construyen las barras con espacios equilibrados y bordes blancos.
        barras = ax.bar(
            frecuencia_departamentos.index,
            frecuencia_departamentos.values,
            color=colores_barras[:len(frecuencia_departamentos)],
            width=0.68,
            edgecolor="white",
            linewidth=1.2
        )

        # Se muestran las cantidades encima de cada barra
        # para facilitar la comparación entre departamentos.
        ax.bar_label(
            barras,
            padding=5,
            fontsize=10
        )

        # Se amplía ligeramente el eje vertical para evitar
        # que las etiquetas numéricas queden cortadas.
        ax.set_ylim(0, frecuencia_departamentos.max() * 1.12)

        # Se conservan los títulos y tamaños utilizados en la Tarea 3.
        ax.set_title(
            "Cantidad de empleados por departamento",
            fontsize=14,
            pad=14
        )
        ax.set_xlabel("Departamento", fontsize=11)
        ax.set_ylabel("Número de empleados", fontsize=11)

        # Se configura una cuadrícula horizontal tenue
        # para facilitar la lectura de las cantidades.
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.35)
        ax.grid(axis="x", visible=False)

        # Se eliminan los bordes superior y derecho
        # para mantener una presentación limpia.
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Se presenta la figura en Streamlit y se libera el espacio utilizado.
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        st.caption("La altura de cada barra permite comparar cuántos empleados pertenecen a cada departamento.")

    else:
        st.info("No hay registros disponibles para generar esta visualización.")


    # 10. Relación entre nivel del cargo e ingreso mensual

    st.subheader("Relación entre nivel del cargo e ingreso mensual")

    if not dff.empty:

        # Se utiliza un diagrama de dispersión para analizar
        # la relación entre el nivel del cargo y el ingreso mensual.
        # El color permite diferenciar a los empleados según su rotación.
        fig, ax = plt.subplots(figsize=(10, 6))

        # Se recupera la paleta de colores utilizada en la Tarea 3
        # para conservar la identidad visual del análisis anterior.
        colores_rotacion_scatter = {
            "No": "#176B73",
            "Yes": "#E76F51"
        }

        # Se representa la relación entre JobLevel y MonthlyIncome.
        # Se conserva la distribución completa de los ingresos,
        # incluyendo los posibles valores atípicos identificados
        # durante el análisis exploratorio de la Tarea 3.
        sns.scatterplot(
            data=dff,
            x="JobLevel",
            y="MonthlyIncome",
            hue="Attrition",
            hue_order=["No", "Yes"],
            palette=colores_rotacion_scatter,
            alpha=0.55,
            s=55,
            edgecolor="white",
            linewidth=0.3,
            ax=ax
        )

        # Se agregan el título, las etiquetas y la leyenda
        # para facilitar la interpretación de las variables.
        ax.set_title(
            "Relación entre nivel del cargo e ingresos mensuales",
            fontsize=14,
            pad=12
        )
        ax.set_xlabel("Nivel del cargo (JobLevel)", fontsize=11)
        ax.set_ylabel("Ingresos mensuales (MonthlyIncome)", fontsize=11)
        ax.legend(title="Rotación")

        # Se mantiene el rango vertical completo para evitar
        # ocultar los ingresos extremos de la distribución original.
        # No se eliminan ni modifican observaciones del conjunto de datos.
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.35)
        ax.grid(axis="x", visible=False)

        # Se presenta la figura en Streamlit y se libera el espacio
        # utilizado para construirla.
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        st.caption("Los puntos muestran cómo cambian los ingresos según el nivel del cargo y distinguen a quienes permanecen de quienes salen.")

    else:
        st.info("No hay registros disponibles para generar esta visualización.")



    # 11. Ingreso mensual promedio por departamento y condición de rotación

    st.subheader("Ingreso mensual promedio por departamento y condición de rotación")

    if not dff.empty:

        # Se calcula el ingreso mensual promedio para cada combinación
        # de departamento y condición de rotación. Se utiliza dff para
        # que los resultados correspondan a los filtros seleccionados.
        ingresos_departamento = (
            dff.groupby(
                ["Department", "Attrition"],
                observed=True
            )["MonthlyIncome"]
            .mean()
            .reset_index()
        )

        # Se recupera la combinación de colores de la Tarea 3
        # para mantener la misma identificación visual de la rotación.
        colores_rotacion = {
            "No": "#176B73",
            "Yes": "#E76F51"
        }

        # Se construye un gráfico de barras agrupadas para comparar
        # los ingresos promedio entre departamentos y condiciones
        # de rotación.
        fig, ax = plt.subplots(figsize=(11, 6))

        sns.barplot(
            data=ingresos_departamento,
            x="Department",
            y="MonthlyIncome",
            hue="Attrition",
            hue_order=["No", "Yes"],
            palette=colores_rotacion,
            ax=ax
        )

        # Se agregan el título, las etiquetas y la leyenda para
        # facilitar la identificación de cada grupo comparado.
        ax.set_title(
            "Ingreso mensual promedio por departamento y condición de rotación",
            fontsize=14,
            pad=12
        )
        ax.set_xlabel("Departamento", fontsize=11)
        ax.set_ylabel("Ingreso mensual promedio", fontsize=11)

        ax.legend(title="Rotación")

        ax.tick_params(axis="x", rotation=10)

        # Se incorpora una cuadrícula horizontal tenue para
        # facilitar la comparación de los promedios.
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.35)
        ax.grid(axis="x", visible=False)

        # Se eliminan los bordes superior y derecho para
        # conservar una presentación visual limpia.
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Se presenta la figura en Streamlit y se libera el espacio
        # utilizado para construirla.
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        st.caption("La comparación permite observar cómo varían los ingresos promedio entre departamentos y grupos de rotación.")

    else:
        st.info("No hay registros disponibles para generar esta visualización.")


    # 12. Distribución de ingresos mensuales y revisión de valores atípicos

    st.subheader("Distribución de ingresos mensuales y valores atípicos")

    if not dff.empty:

        # Se utiliza el conjunto completo para establecer los límites
        # de referencia del método IQR, evitando que los filtros
        # del dashboard modifiquen el criterio original de detección.
        ingresos_originales = bibm["MonthlyIncome"]

        q1_ingresos = ingresos_originales.quantile(0.25)
        q3_ingresos = ingresos_originales.quantile(0.75)
        rango_iqr = q3_ingresos - q1_ingresos

        limite_inferior = q1_ingresos - (1.5 * rango_iqr)
        limite_superior = q3_ingresos + (1.5 * rango_iqr)

        # Se identifican los posibles valores atípicos dentro
        # de los registros que cumplen los filtros seleccionados.
        atipicos_filtrados = dff[
            (dff["MonthlyIncome"] < limite_inferior) |
            (dff["MonthlyIncome"] > limite_superior)
        ]

        # Se calcula el percentil 95 del conjunto original
        # para utilizarlo como referencia de ampliación visual.
        limite_visual = ingresos_originales.quantile(0.95)


        # Se presentan los resultados principales de la revisión.
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Registros seleccionados",
            f"{len(dff):,}"
        )

        col2.metric(
            "Posibles valores atípicos",
            f"{len(atipicos_filtrados):,}"
        )

        col3.metric(
            "Límite superior IQR",
            f"{limite_superior:,.0f}"
        )

        # Se explica el criterio utilizado para identificar
        # posibles valores atípicos.
        st.caption(
            "La identificación se realiza mediante el rango intercuartílico "
            "(IQR), utilizando como referencia la distribución original "
            "de MonthlyIncome."
        )

        # GRÁFICO 4A: distribución completa de los ingresos.
        # Se conserva la escala original para mostrar todos los valores,
        # incluyendo los posibles valores atípicos.
        fig, ax = plt.subplots(figsize=(12, 5))

        sns.boxplot(
            x=dff["MonthlyIncome"],
            color="#22616A",
            ax=ax
        )

        ax.set_title(
            "Distribución completa de ingresos mensuales",
            fontsize=14,
            pad=12
        )
        ax.set_xlabel("Ingresos mensuales", fontsize=11)

        ax.set_axisbelow(True)
        ax.grid(axis="x", alpha=0.35)
        ax.grid(axis="y", visible=False)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        st.caption("Este gráfico conserva todos los ingresos y permite reconocer los valores más alejados del grupo central.")

        # GRÁFICO 4B: ampliación de la distribución central.
        # Se utiliza el percentil 95 del conjunto original como
        # límite visual, sin eliminar ni modificar observaciones.
        fig, ax = plt.subplots(figsize=(12, 5))

        sns.boxplot(
            x=dff["MonthlyIncome"],
            color="#D9A04F",
            ax=ax
        )

        ax.set_title(
            "Distribución central de ingresos mensuales",
            fontsize=14,
            pad=12
        )
        ax.set_xlabel("Ingresos mensuales", fontsize=11)

        ax.set_xlim(0, limite_visual)

        ax.set_axisbelow(True)
        ax.grid(axis="x", alpha=0.35)
        ax.grid(axis="y", visible=False)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
        st.caption("La ampliación facilita observar dónde se concentra la mayor parte de los ingresos, sin retirar los registros extremos de la base.")

        # Se informa que la ampliación corresponde únicamente
        # a un ajuste de visualización y no a una eliminación de datos.
        st.info(
            "La segunda gráfica utiliza un límite visual basado en el "
            "percentil 95 de los ingresos originales. Los registros "
            "extremos se conservan en el conjunto de datos y se pueden "
            "observar en la primera gráfica."
        )

    else:
        st.info("No hay registros disponibles para analizar la distribución.")

with tab3:
    # 13. Validación estadística: comparación de ingresos según rotación

    st.subheader("Comparación de ingresos según la condición de rotación")

    # La prueba se calcula sobre los registros que cumplen los filtros activos.
    ingresos_permanece = dff.loc[
        dff["Attrition"] == "No", "MonthlyIncome"
    ].dropna()

    ingresos_rotacion = dff.loc[
        dff["Attrition"] == "Yes", "MonthlyIncome"
    ].dropna()

    alpha = 0.05

    if len(ingresos_permanece) >= 2 and len(ingresos_rotacion) >= 2:
        prueba_ingresos = stats.ttest_ind(
            ingresos_permanece,
            ingresos_rotacion,
            equal_var=False
        )

        col1, col2, col3 = st.columns(3)
        col1.metric(
            "Ingreso promedio (permanecen)",
            f"${ingresos_permanece.mean():,.2f}"
        )
        col2.metric(
            "Ingreso promedio (presentan rotación)",
            f"${ingresos_rotacion.mean():,.2f}"
        )
        col3.metric("Valor p", f"{prueba_ingresos.pvalue:.3e}")

        if prueba_ingresos.pvalue < alpha:
            st.success(
                "En los registros seleccionados, los ingresos promedio de ambos grupos "
                "son diferentes. La diferencia observada difícilmente se explica "
                "únicamente por variaciones aleatorias de esta muestra."
            )
        else:
            st.info(
                "Con los registros seleccionados no se encontró evidencia suficiente "
                "para afirmar que los ingresos promedio sean diferentes."
            )

        st.markdown(
            "La comparación permite identificar si los ingresos presentan diferencias "
            "entre quienes permanecen en la empresa y quienes salen. Este resultado "
            "no demuestra que el salario sea la causa de la rotación; pueden intervenir "
            "otros factores laborales y personales."
        )

        with st.expander("Detalle técnico de la prueba"):
            st.write("**Hipótesis nula (H0):** los ingresos promedio de ambos grupos son iguales.")
            st.write("**Hipótesis alternativa (H1):** los ingresos promedio de ambos grupos son diferentes.")
            st.write(f"**Estadístico t:** {prueba_ingresos.statistic:.4f}")
            st.write(f"**Valor p:** {prueba_ingresos.pvalue:.6g}")
            st.write(f"**Nivel de significancia:** {alpha}")
            st.write(f"**Empleados que permanecen:** {len(ingresos_permanece)}")
            st.write(f"**Empleados con rotación:** {len(ingresos_rotacion)}")
            st.caption("Se utiliza la prueba t de Welch para comparar dos grupos independientes sin asumir varianzas iguales.")
    else:
        st.warning(
            "Con los filtros actuales no hay suficientes registros en ambos grupos "
            "para realizar la comparación estadística. Amplíe el rango de ingresos "
            "o seleccione otro departamento."
        )

with tab4:
    # 14. Hallazgos para una audiencia no especializada

    st.subheader("¿Qué nos cuentan los datos sobre la rotación del personal?")

    # Los resultados de esta sección se calculan sobre la base completa,
    # para presentar una lectura general que no cambia con los filtros.
    conteo_total = len(bibm)
    conteo_permanece = int((bibm["Attrition"] == "No").sum())
    conteo_rotacion = int((bibm["Attrition"] == "Yes").sum())
    porcentaje_rotacion = conteo_rotacion / conteo_total * 100
    promedio_permanece = bibm.loc[bibm["Attrition"] == "No", "MonthlyIncome"].mean()
    promedio_rotacion = bibm.loc[bibm["Attrition"] == "Yes", "MonthlyIncome"].mean()
    correlacion_nivel_ingreso = bibm["JobLevel"].corr(bibm["MonthlyIncome"])

    st.caption(
        f"Esta lectura utiliza los {conteo_total:,} registros originales del conjunto de datos, "
        "sin aplicar los filtros del panel lateral."
    )

    st.markdown(f"""
    ### ¿Qué analicé?

    Se analizaron **{conteo_total:,} registros de empleados** de la base IBM HR Analytics. La información reúne características laborales y personales, como el departamento, el nivel del cargo, los ingresos mensuales y la condición de permanencia en la organización. El propósito es reconocer qué diferencias aparecen entre quienes continúan trabajando en la empresa y quienes se retiraron.

    ### ¿Qué encontré?

    - **La mayoría permanece en la organización:** {conteo_permanece:,} empleados continúan en la empresa, mientras que {conteo_rotacion:,} presentan rotación, equivalentes al {porcentaje_rotacion:.1f}% del total.
    - **Hay una diferencia en los ingresos:** quienes permanecen reciben en promedio ${promedio_permanece:,.2f} al mes, frente a ${promedio_rotacion:,.2f} entre quienes se retiraron.
    - **El nivel del cargo está estrechamente relacionado con el ingreso:** los cargos de mayor nivel tienden a registrar remuneraciones más altas. La relación observada entre ambas variables es de {correlacion_nivel_ingreso:.2f}.

    ### ¿Qué significa?

    Los resultados muestran que la rotación no se distribuye de manera uniforme y que existen diferencias entre los grupos. El ingreso y el nivel del cargo ayudan a describir esos contrastes, pero no permiten explicar por sí solos por qué una persona decide retirarse. Una diferencia entre grupos o una relación entre variables no demuestra una causa directa.

    ### ¿Qué se recomendaría?

    Conviene revisar la rotación por departamento y nivel del cargo, prestando atención a los grupos donde se concentren más salidas. También sería útil complementar estos datos con información sobre satisfacción laboral, oportunidades de crecimiento, antigüedad y motivos de retiro. De esta manera, la organización podría orientar futuras decisiones con una visión más completa y evitar conclusiones basadas únicamente en el salario.
    """)

    # Primera visualización: comparación de ingresos promedio entre los grupos.
    resumen_ingresos = (
        bibm.assign(Grupo=bibm["Attrition"].map({"No": "Permanecen", "Yes": "Se retiraron"}))
        .groupby("Grupo", observed=True)["MonthlyIncome"]
        .mean()
        .reindex(["Permanecen", "Se retiraron"])
    )

    fig, ax = plt.subplots(figsize=(8, 4))
    barras = ax.bar(
        resumen_ingresos.index,
        resumen_ingresos.values,
        color=["#22616A", "#D9A04F"],
        width=0.58
    )
    ax.bar_label(barras, labels=[f"${v:,.0f}" for v in resumen_ingresos.values], padding=4)
    ax.set_title("Ingreso mensual promedio según permanencia", pad=12)
    ax.set_ylabel("Ingreso mensual promedio")
    ax.set_xlabel("Situación del empleado")
    ax.set_ylim(0, resumen_ingresos.max() * 1.18)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.caption("En promedio, el grupo que permanece en la empresa registra ingresos mensuales más altos.")

    # Segunda visualización: promedio de ingresos para cada nivel del cargo.
    ingresos_por_nivel = bibm.groupby("JobLevel", observed=True)["MonthlyIncome"].mean()

    fig, ax = plt.subplots(figsize=(8, 4))
    barras = ax.bar(
        ingresos_por_nivel.index.astype(str),
        ingresos_por_nivel.values,
        color="#22616A",
        width=0.62
    )
    ax.bar_label(barras, labels=[f"${v:,.0f}" for v in ingresos_por_nivel.values], padding=4)
    ax.set_title("Ingreso mensual promedio por nivel del cargo", pad=12)
    ax.set_xlabel("Nivel del cargo (de menor a mayor jerarquía)")
    ax.set_ylabel("Ingreso mensual promedio")
    ax.set_ylim(0, ingresos_por_nivel.max() * 1.18)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
    st.caption("Los ingresos promedio aumentan a medida que se avanza hacia niveles de cargo superiores.")
