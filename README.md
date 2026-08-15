# 📦 Automatización de Reportes de Stock con IA

Aplicación que lee un inventario desde Excel, genera un análisis automático usando un modelo de IA (Llama, corriendo localmente vía Ollama) y exporta un reporte final en Excel con los datos originales más el análisis generado.

Este proyecto forma parte de un ecosistema de aplicaciones para una pyme ficticia, junto con:
- [SistemaGestionUsuarios](#) — API REST en .NET para gestión de usuarios y tareas
- [SistemaGestionStock](#) — API REST en .NET + CRUD de stock
- Dashboard en React que consume la API de usuarios/tareas

## ¿Qué hace?

1. Subís un Excel con el inventario (producto, categoría, cantidad actual, stock mínimo, precio, proveedor)
2. La app le pasa esos datos a un modelo de IA, que genera un informe con:
   - Productos por debajo del stock mínimo
   - Categorías con más problemas de stock
   - Recomendaciones de acción
3. Descargás un Excel final con dos hojas: los datos originales y el análisis generado

## Stack

- **Python 3.12**
- **Streamlit** — interfaz web simple
- **Pandas + Openpyxl** — lectura y generación de archivos Excel
- **Ollama + Llama 3.2 (1B)** — modelo de IA corriendo 100% local, sin costo de API

## Por qué IA local en vez de una API paga

El proyecto arrancó usando la API de Claude (Anthropic), pero se migró a un modelo local con Ollama para que cualquiera pueda correr el proyecto sin necesidad de cargar una tarjeta ni depender de créditos de una API externa. Esto tiene un trade-off consciente: un modelo de 1B de parámetros es mucho más liviano y rápido en hardware limitado, pero da un análisis menos preciso que un modelo grande en la nube (como Claude o GPT-4). Para un caso de uso real en producción, se recomendaría volver a una API en la nube con un modelo más grande.

## Cómo correrlo localmente

### 1. Instalar Ollama y descargar el modelo

Descargar Ollama desde [ollama.com](https://ollama.com) e instalarlo. Luego:

```bash
ollama pull llama3.2:1b
```

### 2. Clonar el repo y crear el entorno virtual

```bash
git clone <url-del-repo>
cd AutomatizacionStock
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Mac/Linux
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Correr la aplicación

```bash
streamlit run app.py
```

Se abre automáticamente en `http://localhost:8501`.

### 5. Probarlo

Subí el archivo `stock_ejemplo.xlsx` incluido en este repo (datos ficticios de ejemplo) y hacé clic en "Generar análisis con IA". El análisis puede tardar 1-2 minutos, ya que corre en tu propia PC.

## Estructura del proyecto

```
AutomatizacionStock/
├── app.py                  # Aplicación principal (Streamlit)
├── generar_datos_ejemplo.py # Script para generar el Excel de ejemplo
├── stock_ejemplo.xlsx      # Datos ficticios de prueba
├── requirements.txt
└── README.md
```

## Posibles mejoras futuras

- Permitir elegir entre modelo local (Ollama) o API en la nube (Claude/GPT) desde la interfaz
- Programar la generación automática de reportes semanales
- Conectar directamente con la API del proyecto de Stock, en vez de subir el Excel manualmente
- Agregar gráficos al reporte de Excel (no solo texto)
