
# Análisis de rotación del personal

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado en Python mediante Streamlit, a partir del conjunto de datos IBM HR Analytics Employee Attrition & Performance.

La aplicación permite explorar información relacionada con los empleados, comparar indicadores entre departamentos y analizar diferencias en los ingresos mensuales según la condición de rotación del personal.

## Objetivo

Comunicar los principales resultados del análisis exploratorio realizado en la Tarea 3 mediante visualizaciones interactivas y herramientas de validación estadística.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Funcionalidades

- Exploración general de los registros.
- Filtrado por departamento.
- Selección de rangos de ingresos mensuales.
- Visualización de distribuciones y comparaciones.
- Identificación visual de valores atípicos.
- Comparación estadística de ingresos según la condición de rotación mediante la prueba t de Welch.
- Presentación de hallazgos en lenguaje comprensible.

## Estructura del proyecto

```text
DASHBOARD/
│
├── app.py
├── requirements.txt
├── README.md
└── DD_WA_Fn-UseC_-HR-Employee-Attrition.csv
```

## Instalación y ejecución

1. Clonar el repositorio.
2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```bash
streamlit run app.py
```

## Fuente de datos

IBM HR Analytics Employee Attrition & Performance.

El conjunto de datos contiene información de 1.470 registros de empleados y 35 variables.

## Autor

Juan Diego Rivadeneira Santacruz
