import streamlit as st
import sympy as sp

# CONFIGURACIÓN

st.set_page_config(
    page_title = "Calculadora de límites",
    page_icon = "📘",
    layout = "wide",
    initial_sidebar_state="collapsed"
)

# CONTROL DEL MENÚ
if "seccion" not in st.session_state:
    st.session_state.seccion = "Límite"

st.title("Plataforma Digital Interactiva para la Enseñanza y el Aprendizaje del Cálculo")

st.write("Explora funciones, límites, derivadas, integrales y series.")

st.write("Para operaciones básicas:")

st.markdown(r"""
- $1+2$: `1+2`
- $1-2$: `1-2`
- $1\times 2$: `1*2`
- $\frac{1}{2}$: `1/2`
- $2^3$: `2^3` o `2**3`
""")

st.write("Para valores y funciones especiales:")

st.markdown(r"""
- $\pi$: `pi`
- $e^x$: `exp(x)`
- $\sqrt{x}$: `sqrt(x)`
- $\sqrt[n]{x}$: `(x)^(1/n)`
- $x!$: `factorial(x)`
- $\infty$: `inf`

Soporta: sin, cos, tan, cot, sec, csc, asin, acos, atan, acot, asec, acsc, sinh, cosh, tanh, coth, sech, csch, asinh, acosh, atanh, acoth, asech, acsch.
""")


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

with st.sidebar:
    
    st.divider()
    st.markdown("### Manda sugerencias a este contacto")
    st.markdown("📱 [WhatsApp](https://wa.me/51957378781)")

    st.divider()
    st.markdown("### También puedes responder esta encuesta de satisfacción:")
    st.markdown("https://forms.gle/KqhEsEMA9wQh3NKt9")

st.divider()

columnas = st.columns(2)

with columnas[0]:
    st.markdown("### Contacto")

    st.write("Si tienes alguna consulta o sugerencia, puedes comunicarte conmigo:")

    st.markdown("📱 **WhatsApp:** [+51 957 378 781](https://wa.me/51957378781)")

with columnas[1]:
    st.markdown("### Satisfacción")

    st.write("Puedes responder esta encuesta de satisfacción:")

    st.markdown("https://forms.gle/KqhEsEMA9wQh3NKt9")