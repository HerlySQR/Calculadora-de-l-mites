import streamlit as st
import sympy as sp

# CONFIGURACIÓN

st.set_page_config(
    page_title = "Calculadora de límites",
    page_icon = "📘",
    layout = "wide"
)

# CONTROL DEL MENÚ
if "seccion" not in st.session_state:
    st.session_state.seccion = "Límite"

st.title("Calculadora de límites")

st.write("Explora funciones, límites, derivadas, integrales y series.")

st.write("Para operaciones básicas:")

st.markdown(
    r"- $1+2:\quad$1+2"
)

st.markdown(
    r"- $1-2:\quad$1-2"
)

st.markdown(
    r"- $1\times 2:\quad$1*2"
)

st.markdown(
    r"- $\frac{1}{2}:\quad$1/2"
)

st.markdown(
    r"- $2^3:\quad$2^3 o 2**3"
)

st.write("Para valores y funciones especiales:")

st.write(
    r"- $\pi:\quad$pi"
)
st.write(
    r"- $e^x:\quad$exp(x)"
)
st.write(
    r"- $\sqrt{x}:\quad$sqrt(x)"
)
st.write(
    r"- $\sqrt[n]{x}:\quad$(x)^(1/n)"
)
st.write(
    r"- $x!:\quad$factorial(x)"
)
st.write(
    r"- Soporta: sin, cos, tan, cot, sec, csc, asin, acos, atan, acot, asec, acsc, sinh, cosh, "
    r"tanh, coth, sech, csch, asinh, acosh, atanh, acoth, asech, acsch."
)


# Opciones del menú
opciones = [
    "Límite",
    "Derivada",
    "Integral",
    "Suma infinita",
    "Apéndice"
]

# Crear cinco columnas
columnas = st.columns(5)

# Crear los botones
for columna, opcion in zip(columnas, opciones):
    with columna:
        if st.button(opcion, key = opcion, use_container_width = True):
            st.session_state.seccion = opcion

st.divider()

# Obtener la sección seleccionada
seccion = st.session_state.seccion

# FUNCIÓN PARA MOSTRAR NÚMEROS, ELIMINANDO CEROS INNECESARIOS

# APÉNDICE

if seccion == "Apéndice":
    from apendice import ejecutar_apendice
    ejecutar_apendice()

elif seccion == "Límite":
    from limite import ejecutar_limites
    ejecutar_limites()

elif seccion == "Derivada":
    from derivada import ejecutar_derivadas
    ejecutar_derivadas()

elif seccion == "Integral":
    from integral import ejecutar_integrales
    ejecutar_integrales()

elif seccion == "Suma infinita":
    from suma_infinita import ejecutar_sumas_infinitas
    ejecutar_sumas_infinitas()