import ollama
import pandas as pd
import time

df = pd.read_excel("stock_ejemplo.xlsx")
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

print("Enviando prompt largo, esperando respuesta...")
inicio = time.time()

respuesta = ollama.chat(
    model="llama3.2:1b",
    messages=[{"role": "user", "content": prompt}]
)

fin = time.time()
print(f"Tardó {fin - inicio:.1f} segundos")
print("Respuesta:")
print(respuesta["message"]["content"])