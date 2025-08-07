import streamlit as st
import pandas as pd

# Cargar los datos directamente
@st.cache_data
def load_data():
    data = pd.DataFrame({
        'LEGAJO': [19131, 100207, 20696, 2365, 28822],
        'APELLIDO': ['BELOSO', 'BERALTI', 'BARRIENTOS', 'CABRERA', 'DELGADO'],
        'NOMBRE': ['EMANUEL', 'FACUNDO', 'AXEL', 'MARIO', 'SANTIAGO'],
        'PISO': [2, 2, 2, 2, 2]
    })
    return data

# Cargar datos
empleados = load_data()

# Título de la app
st.title("Búsqueda por Legajo")

# Entrada de búsqueda
legajo_input = st.text_input("Ingrese el número de legajo:")

if legajo_input:
    if legajo_input.isdigit():
        legajo = int(legajo_input)
        resultado = empleados[empleados['LEGAJO'] == legajo]

        if not resultado.empty:
            st.success("Empleado encontrado:")
            st.write("**Apellido:**", resultado.iloc[0]['APELLIDO'])
            st.write("**Nombre:**", resultado.iloc[0]['NOMBRE'])
            st.write("**Piso:**", resultado.iloc[0]['PISO'])
        else:
            st.warning("No se encontró un empleado con ese legajo.")
    else:
        st.error("Por favor, ingrese un número de legajo válido.")
