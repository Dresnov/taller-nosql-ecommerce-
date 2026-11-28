# Taller Práctico: NoSQL (MongoDB), Machine Learning y Streamlit

En este taller trabajaremos el flujo completo de un proyecto de Ciencia de Datos utilizando una base de datos no relacional de comercio electrónico:
1. Conexión y consulta de datos en **MongoDB Atlas**.
2. Preprocesamiento y análisis exploratorio con **Pandas**.
3. Entrenamiento y serialización de un modelo predictivo con **Scikit-Learn**.
4. Creación y despliegue de una interfaz web interactiva con **Streamlit**.

---

## Cómo clonar y abrir el proyecto en Google Antigravity

### 1. Requisitos previos
* Tener instalado **Google Antigravity IDE** y **Python 3.9 o superior**.
* Contar con las extensiones de **Python** y **Jupyter** habilitadas en el editor.

### 2. Clonar el repositorio en Antigravity
Puedes hacerlo de dos formas:

#### Opción A: Desde la interfaz gráfica (Recomendado)
1. Abre **Google Antigravity**.
2. En la pantalla de inicio, selecciona **Clone Repo** (o abre la paleta de comandos con `Ctrl + Shift + P` / `Cmd + Shift + P` y escribe `Git: Clone`).
3. Pega la URL del repositorio:
   ```text
   https://github.com/jaen121/taller-nosql-ecommerce.git
   ```
4. Elige la carpeta de tu computadora donde deseas guardar el proyecto y haz clic en **Open** cuando finalice la descarga.

#### Opción B: Desde la terminal integrada de Antigravity
1. Abre una terminal en Antigravity (`Ctrl + ñ` o menú **Terminal > New Terminal**).
2. Ejecuta los siguientes comandos:
   ```bash
   git clone https://github.com/jaen121/taller-nosql-ecommerce.git
   cd taller-nosql-ecommerce
   ```

---

## Ejecución del Taller

### 1. Preparar el entorno (Opcional pero recomendado)
En la terminal de Antigravity, crea y activa un entorno virtual:
* **En Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
* **En macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 2. Trabajar en el Notebook
1. En el explorador de archivos de Antigravity, abre **`Taller_nosql.ipynb`**.
2. En la esquina superior derecha del notebook, haz clic en **Select Kernel** y elige tu intérprete de Python (o el entorno `venv` que creaste).
3. Ejecuta las celdas en orden secuencial (la primera celda instalará automáticamente las librerías necesarias).

### 3. Ejecutar la aplicación web (Parte final)
Una vez que completes el notebook y se generen los archivos `app.py` y `modelo_taller.joblib`, ejecuta en la terminal de Antigravity:

```bash
streamlit run app.py
```

Se abrirá automáticamente una pestaña en tu navegador con la aplicación interactiva.

