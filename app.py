import streamlit as st
import pandas as pd

st.set_page_config(page_title="STUD7O", layout="wide")

st.title("🎧 STUD7O - Finanzas")

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=[
        "Fecha","Mes","Motivo","Nombre y Apellido","CBU/CUIL","Monto"
    ])

with st.form("form"):
    col1, col2, col3 = st.columns(3)
    fecha = col1.date_input("Fecha")
    motivo = col2.text_input("Motivo")
    nombre = col3.text_input("Nombre y Apellido")

    col4, col5 = st.columns(2)
    cbu = col4.text_input("CBU/CUIL")
    monto = col5.number_input("Monto", step=100)

    submit = st.form_submit_button("Agregar")

    if submit:
        mes = fecha.strftime("%B")
        new_row = pd.DataFrame([[fecha, mes, motivo, nombre, cbu, monto]],
                               columns=st.session_state.data.columns)
        st.session_state.data = pd.concat([st.session_state.data, new_row], ignore_index=True)

st.dataframe(st.session_state.data, use_container_width=True)

st.subheader("Resumen mensual")
resumen = st.session_state.data.groupby("Mes")["Monto"].sum()
st.bar_chart(resumen)
