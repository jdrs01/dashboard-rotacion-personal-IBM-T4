
# Análisis de rotación del personal IBM

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado en Python mediante Streamlit, orientado a la exploración y análisis de la rotación del personal en las organizaciones. La aplicación permite consultar información de los empleados, comparar indicadores entre departamentos y examinar el comportamiento de los ingresos mensuales según la condición de rotación.

Para su desarrollo se utilizó el conjunto de datos **IBM HR Analytics Employee Attrition & Performance**, compuesto por 1.470 registros y 35 variables. Se seleccionó este conjunto de datos porque contiene información sobre características laborales, satisfacción, condiciones de trabajo e ingresos de los empleados, lo que permite explorar posibles patrones relacionados con la permanencia o salida del personal.

El dashboard integra los resultados del análisis exploratorio realizado en la Tarea 3 y permite interactuar con los datos mediante filtros, visualizaciones y una validación estadística de las diferencias entre grupos.

## Captura de pantalla del dashboard

A continuación, se presenta una captura de la aplicación funcionando, donde se observa su interfaz principal y los filtros disponibles para consultar la información.

![Dashboard de análisis de rotación del personal](pantallazo_dashboard.png)

## Acceso al dashboard publicado

La aplicación se encuentra desplegada en Streamlit Community Cloud y puede consultarse mediante el siguiente enlace:

**[Acceder al dashboard interactivo](https://dashboard-rotacion-personal-ibm-t4-ngncvzjvf2ruvfjprzedyl.streamlit.app)**

## Hallazgos principales del análisis exploratorio

- **Distribución por departamentos:** Research & Development concentra 961 empleados, seguido de Sales con 446 y Human Resources con 63.
- **Diferencias en los ingresos:** el ingreso mensual promedio de los empleados que permanecen es de $6.832,74, mientras que para quienes presentan rotación es de $4.787,09.
- **Validación estadística:** la prueba t de Welch obtuvo un valor p aproximado de 4,43 × 10⁻¹³, inferior al nivel de significancia de 0,05. Esto evidencia diferencias estadísticamente significativas entre los ingresos promedio de ambos grupos.
- **Valores atípicos:** la distribución de los ingresos mensuales presenta observaciones alejadas del grupo central, identificables mediante el diagrama de caja.
- **Interactividad:** los filtros de departamento y rango de ingresos permiten actualizar las visualizaciones y los resultados estadísticos según los registros seleccionados.

Los resultados permiten identificar asociaciones presentes en los datos, pero no demuestran que los ingresos sean la causa directa de la rotación del personal.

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
dashboard-rotacion-personal-IBM-T4/
│
├── app.py
├── requirements.txt
├── README.md
├── pantallazo_dashboard.png
└── DD_WA_Fn-UseC_-HR-Employee-Attrition.csv
```

## Instalación y ejecución local

Para ejecutar el proyecto en un entorno local, se deben seguir los siguientes pasos:

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/jdrs01/dashboard-rotacion-personal-IBM-T4.git
   ```

2. Ingresar a la carpeta del proyecto:

   ```bash
   cd dashboard-rotacion-personal-IBM-T4
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Ejecutar la aplicación:

   ```bash
   streamlit run app.py
   ```

5. Abrir en el navegador la dirección local proporcionada por Streamlit, normalmente `http://localhost:8501`.

## Fuente de datos

**IBM HR Analytics Employee Attrition & Performance.**

Conjunto de datos utilizado para explorar las características laborales de los empleados y analizar posibles patrones relacionados con la rotación del personal.

## Autor

**Juan Diego Rivadeneira Santacruz**

**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD).

**Curso:** Programación para el análisis de datos.

**Fecha:** 8 de diciembre de 2026.
