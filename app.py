import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuración de la página
st.set_page_config(page_title="Tendencia de Ventas", layout="centered")

st.title("Tendencia de Ventas Mensuales")

# Datos (idénticos a tu ejemplo)
df = pd.DataFrame({
    "Mes": ["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"],
    "Ventas (en miles)": [20, 27, 25, 32, 38, 41, 47, 53, 58, 62, 65, 70]
})

st.subheader("Datos")
st.dataframe(df, use_container_width=True)

# Opcional: selector para mostrar grid y color
show_grid = st.checkbox("Mostrar cuadrícula", value=True)
color = st.color_picker("Color de la línea", value="#4169E1")  # royalblue

# Gráfico (matplotlib)
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df["Mes"], df["Ventas (en miles)"], marker='o', linestyle='-', color=color)
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas (en miles)")
ax.set_title("Tendencia de Ventas Mensuales")
ax.grid(show_grid)
fig.tight_layout()

st.pyplot(fig)

st.caption("Ejemplo simple con Streamlit + Matplotlib.")
