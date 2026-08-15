import streamlit as st
import pandas as pd
import ollama
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

st.set_page_config(page_title="Reporte de Stock con IA", layout="centered")
st.title("📦 Generador de Reporte de Stock")
st.write("Subí tu Excel de stock y generá un análisis automático con IA.")

archivo = st.file_uploader("Subí el Excel de stock (.xlsx)", type=["xlsx"])

if archivo is not None:
    df = pd.read_excel(archivo)
    st.subheader("Vista previa de los datos")
    st.dataframe(df)

    if st.button("Generar análisis con IA"):
        with st.spinner("Analizando datos con Claude..."):
            datos_texto = df.to_string(index=False)
            prompt = f"""
Sos un analista de stock para una pyme. Te paso el inventario actual en formato tabla.
Analizá los datos y generá un informe breve y claro que incluya:
1. Qué productos están por debajo del stock mínimo (alerta de reposición urgente)
2. Qué categorías tienen más problemas de stock
3. Recomendaciones concretas de acción
Datos del inventario:
{datos_texto}
Respondé en español, de forma clara y organizada con títulos simples.
"""
            respuesta = ollama.chat(
                model="llama3.2:1b",
                messages=[{"role": "user", "content": prompt}]
            )
            analisis = respuesta["message"]["content"]

        st.subheader("📊 Análisis generado")
        st.markdown(analisis)

        nombre_salida = f"reporte_stock_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx"
        wb = openpyxl.Workbook()

        ws_datos = wb.active
        ws_datos.title = "Datos"
        for col_idx, col_name in enumerate(df.columns, start=1):
            cell = ws_datos.cell(row=1, column=col_idx, value=col_name)
            cell.font = Font(name="Arial", bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
        for row_idx, row in enumerate(df.itertuples(index=False), start=2):
            for col_idx, value in enumerate(row, start=1):
                ws_datos.cell(row=row_idx, column=col_idx, value=value).font = Font(name="Arial")

        ws_analisis = wb.create_sheet("Analisis IA")
        ws_analisis.column_dimensions["A"].width = 100
        ws_analisis["A1"] = "Análisis generado por IA"
        ws_analisis["A1"].font = Font(name="Arial", bold=True, size=14)

        lineas = analisis.split("\n")
        for i, linea in enumerate(lineas, start=3):
            cell = ws_analisis.cell(row=i, column=1, value=linea)
            cell.font = Font(name="Arial")
            cell.alignment = Alignment(wrap_text=True)

        wb.save(nombre_salida)

        with open(nombre_salida, "rb") as f:
            st.download_button(
                label="⬇️ Descargar reporte completo (Excel)",
                data=f,
                file_name=nombre_salida,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )