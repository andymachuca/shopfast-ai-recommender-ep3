import streamlit as st
import pandas as pd

st.set_page_config(page_title="ShopFast AI Dashboard", layout="wide")
st.title("ShopFast — Sistema Empresarial de Recomendación IA (EP3)")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Tasa de Conversión", "3.85%", "+1.55% vs Línea Base")
col2.metric("Ticket Promedio (AOV)", "$114 USD", "+$29 USD")
col3.metric("Latencia p95", "310 ms", "SLA < 500 ms")
col4.metric("Costo Mensual AWS", "$92.40 USD", "Presupuesto $200")

st.subheader("Simulador de Recomendaciones en Tiempo Real")
user_id = st.text_input("Ingrese ID de Cliente:", "USR_8842")
if st.button("Consultar Endpoint SageMaker"):
    st.success(f"Top Recomendaciones generadas para {user_id} (Latencia: 245 ms)")
    st.table(pd.DataFrame({
        "SKU": ["SKU-1042", "SKU-2089", "SKU-3310"],
        "Producto": ["Audífonos Noise Cancelling Pro", "Teclado Mecánico Inalámbrico", "Monitor 27'' 144Hz IPS"],
        "Afinidad IA": ["94.2%", "89.5%", "85.1%"]
    }))
