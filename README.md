# Procesamiento de Datos Masivos con MapReduce y Apache Spark

Este repositorio contiene la solución completa para el taller de "Procesamiento de Datos Masivos" del curso de Programación Concurrente y Distribuida. El proyecto implementa análisis de agregación sobre un dataset de 2 millones de registros utilizando dos paradigmas: **MapReduce** (con `mrjob`) y **Apache Spark** (con `PySpark`).

## 📂 Contenido del Repositorio

* `Informe Técnico_...pdf`: El informe final en PDF que resume los hallazgos.
* `Ejercicio 2.1.ipynb`: Notebook de Jupyter con la ejecución de los jobs de MapReduce.
* `Ejercicio 2.2.ipynb`: Notebook de Jupyter con la configuración del entorno y el análisis con Apache Spark.
* `models/`: Carpeta que contiene los scripts de Python para los 3 jobs de MapReduce.
* `.gitignore`: Archivo de configuración que excluye el dataset y los checkpoints de Jupyter.
* `requirements.txt`: Librerías de Python necesarias.

---

## 📊 Dataset (HR Data - 2 Millones de Registros)

* **Archivo:** `HR_Data_MNC_Data Science Lovers.csv`
* **Tamaño:** ~234 MB
* **Fuente:** [Kaggle - HR Data MNC](https://www.kaggle.com/datasets/rohitgrewal/hr-data-mnc)

**Nota Importante:** El dataset **no está incluido** en este repositorio. Los archivos de datos de gran tamaño (Big Data) no deben ser versionados en Git. La carpeta `data/` ha sido excluida del repositorio a través del archivo `.gitignore`.

Para ejecutar los notebooks, descarga el dataset desde el enlace de Kaggle y colócalo en una carpeta `data/` en la raíz del proyecto.

---

## 2.1: Subactividad MapReduce

Se implementaron tres jobs de MapReduce usando la librería `mrjob` de Python para cumplir con las instrucciones del taller.

1.  **`Ejercicio_2_1_ConteoDept.py`**:
    * **Tarea:** (Conteo) Cuenta el número total de empleados por departamento.
    * **Resultado:** `"IT" 601042`, `"Sales" 400031`, etc.

2.  **`Ejercicio_2_1_PromedioExp.py`**:
    * **Tarea:** (Promedio) Calcula el promedio de años de experiencia (`Experience_Years`) por departamento.
    * **Resultado:** `"Finance" 5.022`, `"IT" 5.010`, etc.

3.  **`Ejercicio_2_1_MejorSueldo.py`**:
    * **Tarea:** (Job de 2 Pasos) Encuentra el puesto de trabajo (`Job_Title`) con el salario promedio (`Salary_INR`) más alto.
    * **Resultado:** `"Puesto con mejor sueldo promedio" ["IT Manager", 2098155.78]`

---

## 2.2: Subactividad Apache Spark

Se utilizó PySpark para realizar análisis equivalentes, demostrando la eficiencia y simplicidad de la API de DataFrames.

1.  **Carga y Limpieza:** Se cargaron los 2M de registros con `spark.read.csv(..., inferSchema=True)` y se eliminó la columna `Unnamed: 0`.
2.  **Agregación 1 (Conteo y Promedio):** Reemplaza los dos primeros jobs de MapReduce con una sola consulta `.groupBy("Department").agg(...)`.
3.  **Agregación 2 (Mejor Puesto):** Reemplaza el job de 2 pasos de MapReduce calculando el promedio por `Job_Title`, ordenando (`orderBy`) y tomando el primero (`limit(1)`).
4.  **Exportación:** Los resultados se exportan a una carpeta (no versionada) como CSV, cumpliendo con el requisito del taller.

---

## 🛠️ Configuración del Entorno de Ejecución

Este proyecto requiere una configuración de entorno local específica, resultado de incompatibilidades entre las versiones de Java, Hadoop y `mrjob`.

* **Gestor de Entorno:** **Anaconda / Conda**
* **Entorno:** `mapreduce_env`
* **Versión de Python:** **Python 3.10**
    * *Nota: Se usó Python 3.10 ya que `mrjob` fallaba con Python 3.13+ (error `ModuleNotFoundError: No module named 'pipes'`).*
* **Versión de Java:** **OpenJDK 17 (build 17.0.16+...)**
    * *Nota: El notebook `Ejercicio 2.2.ipynb` detalla la configuración de variables de entorno (`JAVA_HOME`, `PATH`) para forzar a PySpark a usar esta versión.*
* **Versión de Spark:** **4.0.1** (instalada vía `pip`).

### Librerías Clave (ver `requirements.txt`)

* `mrjob`
* `pyspark`
* `findspark`
* `pandas` (para la vista previa de datos)

### Pasos para la Configuración Local (Linux)

1.  Crear el entorno Conda:
    ```bash
    conda create -n mapreduce_env python=3.10
    conda activate mapreduce_env
    ```
2.  Instalar las librerías de Python:
    ```bash
    pip install -r requirements.txt
    ```
3.  Instalar Java 17:
    ```bash
    sudo apt-get install -y openjdk-17-jdk-headless
    ```
4.  **Configurar la terminal ANTES de iniciar Jupyter:**
    ```bash
    export JAVA_HOME="/usr/lib/jvm/java-17-openjdk-amd64"
    export PATH="$JAVA_HOME/bin:$PATH"
    ```
5.  Verificar la versión de Java:
    ```bash
    java -version
    # La salida debe ser "17.0.16"
    ```
6.  Iniciar Jupyter Lab (heredará el `JAVA_HOME` correcto):
    ```bash
    jupyter lab
    ```
7.  Dentro de Jupyter, ejecutar las celdas de `Ejercicio 2.2.ipynb` para configurar las variables de entorno de Spark (`HADOOP_USER_NAME`, `PYSPARK_PYTHON`, etc.) antes de crear la `SparkSession`.
